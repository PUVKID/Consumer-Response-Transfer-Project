import collections
import csv
import hashlib
import json
import math
import statistics
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'결과'
def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def load(path):return json.loads(path.read_text(encoding='utf-8'))
plan=load(ROOT/'실행전_고정설계.json')
source=ROOT.parent/'13차/고정_학습평가자료.csv'
assert hashlib.sha256(source.read_bytes()).hexdigest()==plan['source_sha256']
input_path=ROOT/'측정자료_비식별.csv'
assert hashlib.sha256(input_path.read_bytes()).hexdigest()==plan['input_sha256']
d=rows(input_path)
raw=[r for r in rows(source) if r['split']=='target_test']
mapping={'Korea (the Republic of) - KOR':'KOR','China - CHN':'CHN','Japan - JPN':'JPN'}
items=['aggravating','intrusion','opposite','resist']
assert len(raw)==len(d)==1789
for original,current in zip(raw,d):
    assert current=={'country':mapping[original['country']],'balanced':original['balanced'],**{k:str(8-int(original['C3_defy_'+k])) for k in items}}
separate=load(OUT/'R_별도구문_검증.json')
results=[];verify=[]
for subset in ['full','balanced']:
    dd=[r for r in d if subset=='full' or r['balanced']=='True']
    summary=load(OUT/f'{subset}_configural_summary.json')
    assert not summary['error'] and not summary['warnings']
    assert collections.Counter(r['country'] for r in dd)==summary['n']
    pp=rows(OUT/f'{subset}_configural_parameters.csv')
    assert all(math.isfinite(float(r['se'])) for r in pp)
    group_labels=summary['group_labels']
    thresholds=0;loadings={};max_threshold_error=0
    for r in pp:
        country=group_labels[int(r['group'])-1]
        if r['op']=='|':
            country_rows=[x for x in dd if x['country']==country]
            k=int(r['rhs'][1:]);item=r['lhs']
            probability=sum(int(x[item])<=k for x in country_rows)/len(country_rows)
            expected=statistics.NormalDist().inv_cdf(probability)
            error=abs(expected-float(r['std.all']))
            # Estimated thresholds are jointly optimized; allow 1e-5 numerical
            # discrepancy from the empirical probit, without changing fit gates.
            assert error<1e-5,(subset,country,item,k,error)
            max_threshold_error=max(error,max_threshold_error);thresholds+=1
        elif r['op']=='=~':
            value=float(r['est'])
            expected=value/math.sqrt(value*value+1)
            assert abs(expected-float(r['std.all']))<1e-10
            loadings[country,r['rhs']]=float(r['std.all'])
    assert thresholds==72 and len(loadings)==12
    rr=rows(OUT/f'{subset}_configural_correlation_residuals.csv')
    assert len(rr)==18
    max_residual_error=0
    for r in rr:
        pred=loadings[r['country'],r['item1']]*loadings[r['country'],r['item2']]
        error=abs(pred-float(r['implied_correlation']))
        assert error<1e-10
        assert abs(float(r['observed_polychoric'])-pred-float(r['residual']))<1e-10
        max_residual_error=max(max_residual_error,error)
    m=summary['measures'];g=plan['configural_gate']
    cfi=m.get('cfi.robust',m['cfi.scaled']);rmsea=m.get('rmsea.robust',m['rmsea.scaled'])
    checks={'converged':summary['converged'],'post_check':summary['post_check'],'finite_SE':summary['finite_SE'],
            'CFI':cfi>=g['min_cfi_robust_or_scaled'],'RMSEA':rmsea<=g['max_rmsea_robust_or_scaled'],'SRMR':m['srmr']<=g['max_srmr']}
    passed=all(checks.values())
    assert not passed and not checks['RMSEA']
    results.append({'subset':subset,'n':len(dd),'country_n':summary['n'],'stage':'configural','scaled_chisq':m['chisq.scaled'],'df':m['df.scaled'],
       'scaled_p':separate[subset]['scaled_chisq_tail_probability'],'cfi_robust':cfi,'rmsea_robust':rmsea,'rmsea_ci_lower':m['rmsea.ci.lower.robust'],
       'rmsea_ci_upper':m['rmsea.ci.upper.robust'],'srmr':m['srmr'],'checks':checks,'gate_passed':passed})
    verify.append({'subset':subset,'independently_recomputed_thresholds':thresholds,'threshold_numeric_tolerance':1e-5,'max_threshold_absolute_error':max_threshold_error,
       'standardized_loadings_checked':len(loadings),'correlation_residuals_checked':len(rr),'max_implied_correlation_absolute_error':max_residual_error,
       'same_engine_direct_syntax_refit_max_difference':separate[subset]['direct_model_refit_max_absolute_difference'],
       'residual_country_label_correction':separate[subset]['corrected_residual_country_labels']})
assert len(list(OUT.glob('*_fit.rds')))==2
decision={'round':14,'configural_fits':2,'verification_refits':2,'new_predictive_ML_fits':0,'new_participants':0,
    'results':results,'higher_invariance_tests_run':False,'decision':'stop_at_configural_gate',
    'interpretation':'Mixed fit indices; robust RMSEA exceeded the conservative frozen gate in full and balanced samples. Cross-country equivalence is not established. This does not identify a particular non-invariant item or prove translation bias. No latent mean comparisons or model-driven scale repair this round.',
    'verification':verify,'external_researcher_review':False}
(OUT/'측정검증_결정.json').write_text(json.dumps(decision,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(decision,ensure_ascii=False))
