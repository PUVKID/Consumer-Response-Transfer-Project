args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==3)
root <- normalizePath(args[1], winslash="/", mustWork=TRUE)
subset_name <- args[2]
stage <- args[3]
# Install dependencies from the public requirements or R package notes.
suppressPackageStartupMessages(library(lavaan))
suppressPackageStartupMessages(library(semTools))
suppressPackageStartupMessages(library(jsonlite))
stopifnot(subset_name %in% c("full","balanced"))
eq <- list(configural="", thresholds="thresholds", loadings=c("thresholds","loadings"), intercepts=c("thresholds","loadings","intercepts"))
stopifnot(stage %in% names(eq))
out <- file.path(root,"결과")
prefix <- file.path(out, paste(subset_name, stage, sep="_"))
stopifnot(!file.exists(paste0(prefix,"_fit.rds")))
d <- read.csv(file.path(root,"측정자료_비식별.csv"), fileEncoding="UTF-8", stringsAsFactors=FALSE)
if (subset_name=="balanced") d <- d[d$balanced=="True",]
d$country <- factor(d$country, levels=c("KOR","CHN","JPN"))
items <- c("aggravating","intrusion","opposite","resist")
stopifnot(nrow(d)==ifelse(subset_name=="full",1789L,849L), !anyNA(d))
stopifnot(all(vapply(d[items],function(x)all(x %in% 1:7),logical(1))))
for(g in levels(d$country)) for(it in items) stopifnot(all(table(factor(d[d$country==g,it],levels=1:7))>0))
mod <- "reactance =~ aggravating + intrusion + opposite + resist"
warnings_seen <- character()
started <- format(Sys.time(),tz="UTC",usetz=TRUE)
result <- tryCatch(withCallingHandlers({
  syn <- measEq.syntax(configural.model=mod, data=d, ordered=items,
      parameterization="theta", ID.fac="std.lv", ID.cat="Wu.Estabrook.2016",
      group="country", group.equal=eq[[stage]])
  writeLines(as.character(syn), paste0(prefix,"_syntax.txt"),useBytes=TRUE)
  fit <- cfa(as.character(syn),data=d,group="country",ordered=items,
      estimator="WLSMV",parameterization="theta")
  saveRDS(fit,paste0(prefix,"_fit.rds"))
  measures <- fitMeasures(fit)
  selected <- intersect(c("npar","chisq","df","pvalue","chisq.scaled","df.scaled","pvalue.scaled","cfi","cfi.scaled","cfi.robust","tli.scaled","tli.robust","rmsea","rmsea.scaled","rmsea.robust","rmsea.ci.lower.robust","rmsea.ci.upper.robust","srmr"),names(measures))
  pe <- parameterEstimates(fit,standardized=TRUE)
  write.csv(pe,paste0(prefix,"_parameters.csv"),row.names=FALSE,fileEncoding="UTF-8")
  ss <- lavInspect(fit,"sampstat")
  imp <- fitted(fit)
  residuals <- list()
  for(g in seq_along(ss)) {
    obs <- cov2cor(ss[[g]]$cov); pred <- cov2cor(imp[[g]]$cov)
    for(i in seq_len(ncol(obs)-1L)) for(j in (i+1L):ncol(obs)) {
      residuals[[length(residuals)+1L]] <- data.frame(country=lavInspect(fit,"group.label")[g],item1=colnames(obs)[i],item2=colnames(obs)[j],observed_polychoric=obs[i,j],implied_correlation=pred[i,j],residual=obs[i,j]-pred[i,j])
    }
  }
  write.csv(do.call(rbind,residuals),paste0(prefix,"_correlation_residuals.csv"),row.names=FALSE)
  list(subset=subset_name,stage=stage,converged=lavInspect(fit,"converged"),post_check=lavInspect(fit,"post.check"),
    finite_SE=all(is.finite(pe$se)),n=as.list(table(d$country)),group_labels=lavInspect(fit,"group.label"),
    measures=as.list(measures[selected]),constraints=eq[[stage]],
    lavaan_version=as.character(packageVersion("lavaan")),semTools_version=as.character(packageVersion("semTools")),
    estimator=lavInspect(fit,"options")$estimator,requested_estimator="WLSMV",parameterization="theta",
    test_names=names(lavInspect(fit,"test")),started_at=started,
    completed_at=format(Sys.time(),tz="UTC",usetz=TRUE),error=NULL)
},warning=function(w){warnings_seen <<- c(warnings_seen,conditionMessage(w));invokeRestart("muffleWarning")}),
error=function(e)list(subset=subset_name,stage=stage,error=conditionMessage(e),started_at=started))
result$warnings <- unique(warnings_seen)
write_json(result,paste0(prefix,"_summary.json"),pretty=TRUE,auto_unbox=TRUE,na="null",digits=16)
writeLines(capture.output(sessionInfo()),file.path(out,"R_sessionInfo.txt"))
cat(toJSON(result,auto_unbox=TRUE,na="null",digits=6),"\n")
if(!is.null(result$error)) quit(status=1)
