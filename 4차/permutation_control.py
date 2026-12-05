"""Exploratory target-shuffle diagnostic; no country or causal inference."""
import sys, json, time, hashlib, warnings
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'1차'))
import analyze as base
import numpy as np
import pandas as pd
import openpyxl
from sklearn.model_selection import StratifiedKFold

OUT=ROOT/'결과'; OUT.mkdir(exist_ok=True)
def save(name,value):
    (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False),'utf-8')

def main():
    started=time.time(); fits=0; results=[]
    config={'purpose':'target-shuffle sanity check of prior exploratory benchmark, not hypothesis confirmation',
      'permutations':19,'permutation_seed':20261204,'fold_seed':base.SEED,
      'models':'unchanged four models from 1차/analyze.py; no tuning or best-seed selection',
      'statistic':'OOF RMSE(mean baseline) minus OOF RMSE(model); larger is better',
      'limits':'unrestricted row permutations assume exchangeability, fixed folds, only 19 permutations (minimum tail rank .05), no multiplicity correction; not a causal or confirmatory test',
      'stop_rule':'exactly 19 permutations per experiment, regardless of outcome',
      'base_source_sha256':hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()}
    save('固定設定.json',config)
    original=json.loads((base.OUT/'評価.json').read_text('utf-8'))
    for dataset in range(1,4):
        path=base.ROOT/'공식원본'/f'Dataset{dataset}.xlsx'
        book=openpyxl.load_workbook(path,read_only=True,data_only=True)
        rows=list(book['Data'].values); d=pd.DataFrame(rows[1:],columns=rows[0]).replace('.',np.nan)
        cats=['gender','photo_format','regulatory_focus']+(['psr_condition'] if dataset==2 else [])
        y=pd.to_numeric(d.purchase_intention,errors='coerce'); valid=y.between(1,7)
        d['age']=pd.to_numeric(d.age,errors='coerce');d.loc[~d.age.between(18,100),'age']=np.nan
        X=d.loc[valid,['age']+cats].reset_index(drop=True); y=y[valid].to_numpy(float)
        strata=d.loc[valid,[c for c in cats if c!='gender']].astype(str).agg('|'.join,axis=1)
        splits=list(StratifiedKFold(n_splits=5,shuffle=True,random_state=base.SEED).split(X,strata))
        fold_ids=np.full(len(y),-1)
        for f,(_,test) in enumerate(splits): fold_ids[test]=f
        saved=pd.read_csv(base.OUT/f'Dataset{dataset}_分割.csv')
        assert np.array_equal(fold_ids,saved['fold'].to_numpy())
        rng=np.random.default_rng(20261204+dataset); null={k:[] for k in base.models(cats) if k!='平均基準線'}
        for iteration in range(19):
            order=rng.permutation(len(y)); target=y[order]; predictions={}; notes={}
            for name in base.models(cats):
                pred=np.full(len(y),np.nan); notes[name]=[]
                for train,test in splits:
                    model=base.models(cats)[name]
                    with warnings.catch_warnings(record=True) as caught:
                        warnings.simplefilter('always');model.fit(X.iloc[train],target[train])
                    notes[name].extend(str(w.message) for w in caught)
                    pred[test]=model.predict(X.iloc[test]); fits+=1
                assert np.isfinite(pred).all();predictions[name]=pred
            errors={k:float(np.sqrt(np.mean((target-v)**2))) for k,v in predictions.items()}
            for name in null: null[name].append(errors['平均基準線']-errors[name])
            # Preserve all target mappings and predictions for arithmetic recomputation.
            pd.DataFrame({'source_row':np.arange(len(y)),'permuted_from_row':order,'fold':fold_ids,'target':target,**predictions}).to_csv(OUT/f'Dataset{dataset}_shuffle{iteration+1:02}.csv',index=False)
            save('進行.json',{'state':'running','dataset':dataset,'permutation':iteration+1,'fits':fits,'seconds':time.time()-started})
            print(f'dataset={dataset} shuffle={iteration+1}/19 fits={fits}',flush=True)
        observed={v['model']:v['rmse'] for v in original if v['dataset']==dataset}
        for name,values in null.items():
            delta=observed['平均基準線']-observed[name]
            results.append({'dataset':dataset,'model':name,'n':len(y),'observed_delta_rmse':delta,
              'shuffled_delta_rmse':values,'null_median':float(np.median(values)),
              'tail_rank_exploratory':float((1+sum(v>=delta for v in values))/20),
              'interpretation':'exploratory diagnostic only; no adjusted significance or country inference'})
        save('評価.json',results)
    save('進行.json',{'state':'complete','fits':fits,'permutations':57,'saved_prediction_files':57,'seconds':time.time()-started,'country_comparison_complete':False})
if __name__=='__main__':main()
