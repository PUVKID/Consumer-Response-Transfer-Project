import hashlib,json,sys,time,warnings
from pathlib import Path
# Install dependencies from the public requirements or R package notes.
import numpy as np
import pandas as pd
import joblib
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier

ROOT=Path(__file__).resolve().parent;OUT=ROOT/'결과';OUT.mkdir(exist_ok=True)
SEED=20261215
def save(name,x):(OUT/name).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def metrics(y,p):
    q=np.clip(p,1e-15,1-1e-15)
    return {'brier':float(np.mean((p-y)**2)),'log_loss':float(-np.mean(y*np.log(q)+(1-y)*np.log(1-q))),'mean_bias':float(np.mean(p-y)),'observed_rate':float(np.mean(y)),'predicted_rate':float(np.mean(p))}
def main():
    started=time.time();split=json.loads((ROOT/'학습전_분할검증.json').read_text(encoding='utf-8'))
    data=ROOT/'고정_프레이밍_학습평가자료.csv'
    assert hashlib.sha256(data.read_bytes()).hexdigest()==split['sample_sha256']
    plan={'seed':SEED,'fixed_before_first_fit':True,'preregistered':False,'outcome_counts_seen':True,'prior_round_results_seen':True,
      'question':'Does message framing add predictive value beyond age, gender and wording version in country-code holdout samples?',
      'outcome':'C1_infoseeking == 1 (yes to a question about wanting information at study end), not observed click or purchase',
      'features':{'base':['age','gender','version'],'frame':['age','gender','version','frame']},
      'models':'one shared Mean prior plus Logistic, RandomForest, MLP each with base and added-frame inputs; exactly7 fits',
      'settings':{'Logistic':{'C':1,'max_iter':1000},'RandomForest':{'n_estimators':100,'max_depth':10,'min_samples_leaf':100,'n_jobs':2},'MLP':{'hidden_layer_sizes':[32,16],'alpha':1,'learning_rate_init':0.001,'max_iter':300,'early_stopping':True,'n_iter_no_change':20}},
      'weights':'equal total training weight per foreign country/region code; standardization and categories fitted on training only',
      'holdout_codes':['KOR','JPN','CHN','HKG','MAC','TWN','PRK'],'sample_sha256':split['sample_sha256'],
      'metrics':['Brier score','log loss','mean prediction bias'],'evaluations':'full and six-randomized-group-balanced existing subsets, each country separately',
      'uncertainty':'paired added-frame minus base Brier difference, 2000 within-six-group bootstrap replicates, fixed trained models, no multiplicity adjustment',
      'stop_rule':'no target tuning, no extra seeds or architecture search, no stopping by favorable target score',
      'limitations':['respondent country position not representative domestic market','binary self-report not validated behavior','demographic/version inputs limited','differences between fitted models not causal framing effects','do not assert novelty from absence in a short search']}
    planpath=ROOT/'학습전_고정설계.json';assert not planpath.exists();planpath.write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
    d=pd.read_csv(data,dtype={'version':str,'gender':str,'frame':str});tr=d[d.split=='foreign_train'].copy();te=d[d.split=='target_test'].copy()
    assert len(tr)==13998 and len(te)==1770 and tr.country.nunique()==47
    assert not set(tr.unique_id)&set(te.unique_id)
    assert not set(tr.country.str[-3:])&set(plan['holdout_codes'])
    w=tr.country.map(len(tr)/(tr.country.nunique()*tr.country.value_counts()));y=tr.selected_yes.to_numpy(int)
    all_results=[];receipts=[];pred=te[['unique_id','country','group','balanced','selected_yes']].copy();models={}
    jobs=[('Mean','shared')]+[(n,v)for n in ['Logistic','RandomForest','MLP']for v in ['base','frame']]
    for name,variant in jobs:
        features=plan['features']['base'if variant=='shared'else variant]
        if name=='Mean':m=DummyClassifier(strategy='prior')
        else:
            cols=['gender','version']+(['frame']if variant=='frame'else[])
            prep=ColumnTransformer([('age',StandardScaler(),['age']),('categorical',OneHotEncoder(handle_unknown='ignore',sparse_output=False),cols)])
            estimator=LogisticRegression(C=1,max_iter=1000)if name=='Logistic'else RandomForestClassifier(n_estimators=100,max_depth=10,min_samples_leaf=100,n_jobs=2,random_state=SEED)if name=='RandomForest'else MLPClassifier(hidden_layer_sizes=(32,16),alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED)
            m=Pipeline([('prep',prep),('model',estimator)])
        key=f'{name}_{variant}';path=OUT/f'{key}.joblib';assert not path.exists()
        with warnings.catch_warnings(record=True)as notes:
            warnings.simplefilter('always');m.fit(tr[features],y,**({'sample_weight':w}if name=='Mean'else{'model__sample_weight':w}))
        joblib.dump(m,path);models[key]=m
        prob=m.predict_proba(te[features])[:,list(m.classes_).index(1)]
        assert np.isfinite(prob).all()and((prob>=0)&(prob<=1)).all()
        pred[key]=prob
        receipts.append({'key':key,'features':features,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'warnings':sorted(set(str(n.message)for n in notes)),'iterations':int(m.named_steps['model'].n_iter_)if name=='MLP'else None})
        for subset in ['full','balanced']:
            for country in te.country.unique():
                mask=(te.country==country)&((te.balanced==True)if subset=='balanced'else True)
                all_results.append({'key':key,'model':name,'variant':variant,'country':country,'subset':subset,'n':int(mask.sum()),**metrics(te.loc[mask,'selected_yes'].to_numpy(int),prob[mask.to_numpy()])})
        save('진행.json',{'state':'running','completed_fits':len(receipts),'planned_fits':7,'last':key});print('Fit',key,len(receipts),'/7',flush=True)
    pred.to_csv(OUT/'전체_평가예측.csv',index=False,encoding='utf-8-sig');save('평가.json',all_results);save('학습영수증.json',receipts)
    rng=np.random.default_rng(SEED);changes=[]
    for subset in ['full','balanced']:
        for country in te.country.unique():
            a=pred[(pred.country==country)&((pred.balanced==True)if subset=='balanced'else True)]
            for name in ['Logistic','RandomForest','MLP']:
                y0=a.selected_yes.to_numpy();delta=(a[name+'_frame'].to_numpy()-y0)**2-(a[name+'_base'].to_numpy()-y0)**2
                groups=a.group.to_numpy();b=np.zeros(2000)
                for g in range(1,7):
                    v=delta[groups==g];b+=v[rng.integers(len(v),size=(2000,len(v)))].sum(axis=1)
                b/=len(a);lo,hi=np.quantile(b,[.025,.975])
                changes.append({'model':name,'country':country,'subset':subset,'n':len(a),'delta_brier_frame_minus_base':float(delta.mean()),'low':float(lo),'high':float(hi)})
    save('프레이밍_추가가치_구간.json',changes)
    save('진행.json',{'state':'complete','completed_fits':7,'planned_fits':7,'evaluation_rows':len(all_results),'paired_interval_rows':len(changes),'seconds':time.time()-started,'newly_recruited_participants':0})
    print('Complete:7 saved models,',len(all_results),'metric rows,',len(changes),'paired intervals',flush=True)
if __name__=='__main__':main()
