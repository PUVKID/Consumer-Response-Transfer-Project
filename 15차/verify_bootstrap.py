import csv,json,math
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'결과'
with (OUT/'전체_평가예측.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
expected=json.loads((OUT/'프레이밍_추가가치_구간.json').read_text(encoding='utf-8'))
rng=np.random.default_rng(20261215);countries=list(dict.fromkeys(r['country']for r in rows));checked=0
def quantile(values,p):
    v=sorted(values);x=(len(v)-1)*p;i=math.floor(x);a=x-i
    return v[i]*(1-a)+v[min(i+1,len(v)-1)]*a
for subset in ['full','balanced']:
    for country in countries:
        selected=[r for r in rows if r['country']==country and(subset=='full'or r['balanced']=='True')]
        for model in ['Logistic','RandomForest','MLP']:
            samples=[0.0]*2000
            for group in range(1,7):
                rr=[r for r in selected if int(r['group'])==group]
                delta=[(float(r[model+'_frame'])-int(r['selected_yes']))**2-(float(r[model+'_base'])-int(r['selected_yes']))**2 for r in rr]
                indices=rng.integers(len(rr),size=(2000,len(rr)))
                for k,draw in enumerate(indices):samples[k]+=math.fsum(delta[i]for i in draw)
            samples=[x/len(selected)for x in samples]
            a=next(r for r in expected if r['model']==model and r['country']==country and r['subset']==subset)
            assert abs(quantile(samples,.025)-a['low'])<1e-12
            assert abs(quantile(samples,.975)-a['high'])<1e-12
            checked+=1
receipt={'intervals_recomputed':checked,'replicates_each':2000,'method':'same frozen random stream; independent scalar fsum and sorted linear-interpolation quantiles','frozen_models_only':True,'training_uncertainty_or_multiplicity_accounted':False,'external_researcher_review':False}
(OUT/'구간_별도산술검증.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(receipt,ensure_ascii=False))
