args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==1)
root <- normalizePath(args[1],winslash="/",mustWork=TRUE)
# Install dependencies from the public requirements or R package notes.
suppressPackageStartupMessages(library(lavaan));library(jsonlite)
d <- read.csv(file.path(root,"측정자료_비식별.csv"),fileEncoding="UTF-8",stringsAsFactors=FALSE)
items <- c("aggravating","intrusion","opposite","resist")
checks <- list()
for(s in c("full","balanced")) {
  dd <- if(s=="full") d else d[d$balanced=="True",]
  fit <- readRDS(file.path(root,"결과",paste0(s,"_configural_fit.rds")))
  groups <- lavInspect(fit,"group.label")
  stopifnot(identical(as.integer(lavInspect(fit,"nobs")),as.integer(table(factor(dd$country,levels=groups)))))
  pt <- parameterTable(fit)
  stopifnot(sum(pt$op=="=~")==12L,sum(pt$op=="|")==72L,
    all(pt$free[pt$op=="|"]>0), length(unique(pt$free[pt$op=="|"]))==72L,
    all(pt$free[pt$op=="=~"]>0),length(unique(pt$free[pt$op=="=~"]))==12L,
    all(pt$est[pt$op=="~~" & pt$lhs==pt$rhs]==1),
    all(pt$est[pt$op=="~1"]==0))
  original_data <- lavInspect(fit,"data")
  for(g in seq_along(groups)) stopifnot(isTRUE(all.equal(unname(original_data[[g]]),unname(as.matrix(dd[dd$country==groups[g],items])),tolerance=0,check.attributes=FALSE)))
  # Independent direct syntax; no generated semTools model is reused.
  direct <- cfa("reactance =~ aggravating + intrusion + opposite + resist",data=dd,
      ordered=items,group="country",group.label=groups,estimator="WLSMV",
      parameterization="theta",std.lv=TRUE)
  keys <- c("chisq.scaled","df.scaled","cfi.robust","rmsea.robust","srmr")
  difference <- max(abs(fitMeasures(fit,keys)-fitMeasures(direct,keys)))
  stopifnot(difference<1e-7,lavInspect(direct,"converged"),lavInspect(direct,"post.check"))
  # Regenerate labelled residuals from stored objects using actual group order.
  ss <- lavInspect(fit,"sampstat");imp <- fitted(fit);rr <- list()
  for(g in seq_along(groups)) {
    obs <- cov2cor(ss[[g]]$cov);pred <- cov2cor(imp[[g]]$cov)
    for(i in seq_len(ncol(obs)-1L))for(j in (i+1L):ncol(obs)) rr[[length(rr)+1L]] <- data.frame(country=groups[g],item1=colnames(obs)[i],item2=colnames(obs)[j],observed_polychoric=obs[i,j],implied_correlation=pred[i,j],residual=obs[i,j]-pred[i,j])
  }
  path <- file.path(root,"결과",paste0(s,"_configural_correlation_residuals.csv"))
  old <- read.csv(path)
  revised <- do.call(rbind,rr)
  corrected_labels <- sum(old$country!=revised$country)
  if(corrected_labels>0) file.copy(path,sub(".csv$","_before_group_label_correction.csv",path),overwrite=FALSE)
  write.csv(revised,path,row.names=FALSE)
  checks[[s]] <- list(direct_model_refit_max_absolute_difference=difference,
      stored_data_matches_input=TRUE,free_loadings=12L,free_thresholds=72L,
      corrected_residual_country_labels=corrected_labels,group_labels=groups,
      scaled_chisq_tail_probability=pchisq(fitMeasures(fit,"chisq.scaled"),fitMeasures(fit,"df.scaled"),lower.tail=FALSE),
      direct_refit_is_same_data_same_engine_not_external_replication=TRUE)
}
write_json(checks,file.path(root,"결과","R_별도구문_검증.json"),auto_unbox=TRUE,pretty=TRUE,digits=16)
cat(toJSON(checks,auto_unbox=TRUE,digits=6),"\n")
