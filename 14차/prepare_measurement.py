import collections
import csv
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / '13차/고정_학습평가자료.csv'
ITEMS = ['C3_defy_aggravating', 'C3_defy_intrusion', 'C3_defy_opposite', 'C3_defy_resist']
COUNTRY = {'Korea (the Republic of) - KOR': 'KOR', 'China - CHN': 'CHN', 'Japan - JPN': 'JPN'}
OUT = ROOT / '결과'
OUT.mkdir(exist_ok=True)
with SOURCE.open(encoding='utf-8-sig', newline='') as f:
    source = [r for r in csv.DictReader(f) if r['split'] == 'target_test']
assert len(source) == 1789
assert len({r['unique_id'] for r in source}) == 1789
assert collections.Counter(COUNTRY[r['country']] for r in source) == {'KOR':283, 'CHN':460, 'JPN':1046}
records = []
for r in source:
    values = [8-int(r[k]) for k in ITEMS]
    assert all(1 <= x <= 7 for x in values)
    assert abs(sum(values)/4 - float(r['defiance'])) < 1e-12
    records.append({'country':COUNTRY[r['country']], 'balanced':r['balanced'] == 'True', **dict(zip(['aggravating','intrusion','opposite','resist'], values))})
path = ROOT / '측정자료_비식별.csv'
assert not path.exists(), 'Preserve frozen input; do not overwrite'
with path.open('w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=records[0]); w.writeheader(); w.writerows(records)
plan = {
    'created_at':datetime.datetime.now().astimezone().isoformat(),
    'round':14, 'status':'fixed_before_first_CFA_fit_not_preregistered',
    'previous_round_results_seen':True, 'current_CFA_results_seen':False,
    'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
    'n':1789, 'country_n':dict(collections.Counter(r['country'] for r in records)),
    'balanced_country_n':dict(collections.Counter(r['country'] for r in records if r['balanced'])),
    'items_reversed_as_8_minus_raw':ITEMS,
    'model':'reactance =~ aggravating + intrusion + opposite + resist',
    'estimator':'WLSMV', 'parameterization':'theta',
    'identification':{'ID.fac':'std.lv','ID.cat':'Wu.Estabrook.2016'},
    'sequence':['configural','thresholds','thresholds+loadings','thresholds+loadings+intercepts'],
    'configural_gate':{'converged':True,'post_check':True,'finite_SE':True,'min_cfi_robust_or_scaled':0.95,'max_rmsea_robust_or_scaled':0.08,'max_srmr':0.08},
    'subsequent_gate':{'scaled_difference_p_min':0.01,'max_cfi_decrease':0.01,'max_rmsea_increase':0.015,'max_srmr_increase_loadings':0.03,'max_srmr_increase_other':0.01},
    'gate_interpretation':'Conservative project decision rules, not universal cutoffs or proof of equivalence; report all indices and warnings. Stop confirmatory sequence at first failure. No post-hoc residual covariances, dropped items, category merging, or partial invariance this round.',
    'balanced_sensitivity':'Fit same configural model to the frozen 283-per-country subset. Continue equality tests only if full-sample chain and balanced configural gate both pass.',
    'limitations':['country denotes self-reported survey location, not representative domestic market','four items and small degrees of freedom limit fit-index stability','randomized message conditions pooled for screening; country invariance here does not establish condition invariance','test responses used for measurement diagnostics are no longer untouched for future model redesign','no new participants or predictive ML fits'],
    'sources':['https://lavaan.ugent.be/tutorial/cat.html','https://rdrr.io/cran/semTools/man/measEq.syntax.html','https://doi.org/10.1007/s11336-016-9506-0'],
}
(ROOT / '실행전_고정설계.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding='utf-8')
counts=[]
for subset in ['full','balanced']:
    for country in ['KOR','CHN','JPN']:
        rr=[r for r in records if r['country']==country and (subset=='full' or r['balanced'])]
        for item in ['aggravating','intrusion','opposite','resist']:
            c=collections.Counter(r[item] for r in rr)
            for value in range(1,8): counts.append({'subset':subset,'country':country,'item':item,'value':value,'n':c[value]})
(OUT / '범주빈도.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'n':len(records),'balanced':plan['balanced_country_n'],'zero_category_cells':sum(r['n']==0 for r in counts),'input_sha256':plan['input_sha256']}))
