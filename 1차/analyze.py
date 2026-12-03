"""Exploratory prediction benchmark. No country or causal inference."""
from pathlib import Path
import sys, json, csv, time, hashlib, warnings
# Install dependencies from the public requirements or R package notes.
import numpy as np
import pandas as pd
import openpyxl, joblib
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'결과'; OUT.mkdir(exist_ok=True)
SEED = 20261203

def save(name, obj):
    target=OUT/name
    target.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')

def prep(categories):
    return ColumnTransformer([
      ('age',Pipeline([('missing',SimpleImputer(strategy='median')),('scale',StandardScaler())]),['age']),
      ('assigned',OneHotEncoder(handle_unknown='ignore',sparse_output=False),categories)])

def models(categories):
    return {
      '平均基準線':DummyRegressor(strategy='mean'),
      'Ridge':Pipeline([('prep',prep(categories)),('model',Ridge(alpha=10.0))]),
      'RandomForest':Pipeline([('prep',prep(categories)),('model',RandomForestRegressor(n_estimators=200,max_depth=4,min_samples_leaf=15,random_state=SEED,n_jobs=2))]),
      'MLP':Pipeline([('prep',prep(categories)),('model',MLPRegressor(hidden_layer_sizes=(16,8),activation='relu',alpha=1.0,learning_rate_init=.01,max_iter=500,early_stopping=True,n_iter_no_change=30,validation_fraction=.2,random_state=SEED))])}

def main():
    config={'seed':SEED,'target':'purchase_intention','folds':5,'selection':'fixed settings; no hyperparameter search','features':'age,gender,photo_format,regulatory_focus; Dataset2 also assigned psr_condition','excluded':'participant IDs; all response/manipulation-check/attitude/familiarity scores','scope':'Exploratory, not preregistered; within-experiment prediction, no country comparison','stop_rule':'one prespecified benchmark run; no optimize-until-positive loop'}
    save('固定分析設定.json',config)
    results=[]; quality=[]; fits=0; started=time.time()
    for dataset in range(1,4):
        p=ROOT/'공식원본'/f'Dataset{dataset}.xlsx'
        w=openpyxl.load_workbook(p,read_only=True,data_only=True)
        rows=list(w['Data'].values)
        d=pd.DataFrame(rows[1:],columns=rows[0]).replace('.',np.nan)
        assert not d.participant_id.duplicated().any()
        categories=['gender','photo_format','regulatory_focus']
        if dataset==2: categories.append('psr_condition')
        features=['age']+categories
        target=pd.to_numeric(d.purchase_intention,errors='coerce')
        d['age']=pd.to_numeric(d.age,errors='coerce')
        valid=target.between(1,7)
        invalid_age=~d.age.between(18,100)
        d.loc[invalid_age,'age']=np.nan
        X=d.loc[valid,features].reset_index(drop=True); y=target[valid].to_numpy(float)
        ids=d.loc[valid,'participant_id'].to_numpy()
        strata=d.loc[valid,['photo_format','regulatory_focus']+(['psr_condition'] if dataset==2 else [])].astype(str).agg('|'.join,axis=1).to_numpy()
        quality.append({'dataset':dataset,'n_raw':len(d),'n_analyzed':len(y),'missing_target':int((~valid).sum()),'invalid_or_missing_age':int(invalid_age.sum()),'country_field_present':False,'duplicate_response_vectors':int(d.drop(columns=['participant_id']).duplicated().sum()),'between_dataset_identity_linkage':'Unavailable; experiments analyzed separately','condition_cells':pd.Series(strata).value_counts().to_dict()})
        splits=list(StratifiedKFold(n_splits=5,shuffle=True,random_state=SEED).split(X,strata))
        fold_id=np.full(len(y),-1)
        for fold,(_,test) in enumerate(splits): fold_id[test]=fold
        assert (fold_id>=0).all()
        pd.DataFrame({'participant_id':ids,'fold':fold_id}).to_csv(OUT/f'Dataset{dataset}_分割.csv',index=False)
        predictions={}
        for name in models(categories):
            pred=np.full(len(y),np.nan); notes=[]
            for fold,(train,test) in enumerate(splits):
                assert not set(train)&set(test)
                model=models(categories)[name]
                with warnings.catch_warnings(record=True) as caught:
                    warnings.simplefilter('always'); model.fit(X.iloc[train],y[train])
                notes.extend(str(v.message) for v in caught)
                pred[test]=model.predict(X.iloc[test]); fits+=1
                save('進行.json',{'state':'running','dataset':dataset,'model':name,'fold':fold+1,'fits':fits,'seconds':time.time()-started})
            assert np.isfinite(pred).all()
            predictions[name]=pred
            model=models(categories)[name]
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always'); model.fit(X,y)
            notes.extend(str(v.message) for v in caught); fits+=1
            path=OUT/f'Dataset{dataset}_{name}.joblib'; joblib.dump(model,path)
            result={'dataset':dataset,'model':name,'n':len(y),'mae':float(mean_absolute_error(y,pred)),'rmse':float(mean_squared_error(y,pred)**.5),'r2':float(r2_score(y,pred)),'warnings':sorted(set(notes)),'model_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
            if name!='平均基準線':
                diff=np.abs(y-pred)-np.abs(y-predictions['平均基準線'])
                rng=np.random.default_rng(SEED); boot=np.mean(diff[rng.integers(0,len(y),(2000,len(y)))],axis=1)
                result.update(delta_mae_vs_mean=float(diff.mean()),conditional_bootstrap_ci=np.quantile(boot,[.025,.975]).tolist(),ci_caveat='conditional on fitted OOF models; folds share training observations; not a full model-refit confidence interval')
            results.append(result)
            pd.DataFrame({'participant_id':ids,'fold':fold_id,'observed':y,'predicted':pred}).to_csv(OUT/f'Dataset{dataset}_{name}_OOF.csv',index=False)
            save('評価.json',results);save('資料品質.json',quality)
            print(json.dumps({k:v for k,v in result.items() if k not in ['warnings','model_sha256']},ensure_ascii=False),flush=True)
    save('進行.json',{'state':'complete','fits':fits,'saved_models':12,'datasets':3,'participant_records':sum(x['n_analyzed'] for x in quality),'seconds':time.time()-started,'country_comparison_complete':False})

if __name__=='__main__': main()
