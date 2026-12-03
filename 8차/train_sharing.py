"""Exploratory audience estimands with entire country-code holdouts."""
from pathlib import Path
import sys,json,time,hashlib,warnings
# Install dependencies from the public requirements or R package notes.
import numpy as np
import pandas as pd
import joblib
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'결과';OUT.mkdir(exist_ok=True);SOURCE=ROOT.parent/'7차'
SEED=20261208;COUNTRIES={'southkorea':'한국','china':'중국','japan':'일본'}
FEATURES=['Age','Gender','Education.2','condName']
def save(name,obj):(OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),'utf-8')
def prep():
 return ColumnTransformer([('age',Pipeline([('impute',SimpleImputer(strategy='median')),('scale',StandardScaler())]),['Age']),('categories',OneHotEncoder(handle_unknown='ignore',sparse_output=False),['Gender','Education.2','condName'])])
def make(name):
 if name=='Mean':return DummyClassifier(strategy='prior')
 m={'Logistic':LogisticRegression(C=1,max_iter=1000),'RandomForest':RandomForestClassifier(n_estimators=100,max_depth=10,min_samples_leaf=100,random_state=SEED,n_jobs=2),'MLP':MLPClassifier(hidden_layer_sizes=(32,16),alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED)}[name]
 return Pipeline([('prep',prep()),('model',m)])
def prob(model,X,label):
 p=model.predict_proba(X);classes=model.classes_;return p[:,list(classes).index(label)]
def metrics(y,p):
 clipped=np.clip(p,1e-15,1-1e-15)
 return {'brier':float(np.mean((p-y)**2)),'log_loss':float(-np.mean(y*np.log(clipped)+(1-y)*np.log(1-clipped))),'mean_bias':float(np.mean(p-y)),'observed_rate':float(np.mean(y)),'predicted_rate':float(np.mean(p))}
def main():
 started=time.time();fits=0
 audit=json.loads((SOURCE/'판간대조_재계산검증.json').read_text('utf-8'));assert audit['state']=='verified'
 path=SOURCE/'공식정제본_선택필드.csv';assert hashlib.sha256(path.read_bytes()).hexdigest()==audit['selected_file_sha256']
 config={'seed':SEED,'source_sha256':audit['selected_file_sha256'],'raw_codes':{'0':'unwilling','1':'willing','2':'does not use social media'},'primary_event':'Share == 1 among all respondents with known 0/1/2 category; 0 and 2 are distinct raw categories','protocols':{'all_binary':'P(willing) trained on known categories; nonuser is not relabeled refusal','joint_three_class':'P(willing) from 3-category model','hurdle':'P(user) × P(willing | user)','conditional_stress':'P(willing | user) intentionally applied to all for a labeled misuse stress test, not primary comparison','conditional_users':'correct users-only evaluation, different estimand/denominator'},'features':FEATURES,'excluded':'target countries in all fits; SystemJust globally; missing IDs/condition/Share; political orientation, income, SES, language, IDs, country, teams, timers, beliefs, task outcomes','weight':'same base weights for all tasks: each foreign country equal total weight on all known categories; users subset retains relative base weights','settings':'Mean prior; Logistic C1 max_iter1000; RF100 depth10 leaf100; MLP32,16 alpha1 lr.001 max_iter300 early_stopping20; seed fixed','scope':'exploratory follow-up after previous results, no preregistration or fresh blinded data; same source participants, not new people','stop_rule':'exactly 16 fitted models, fixed settings; no search on target results'}
 save('固定設定.json',config);save('進行.json',{'state':'running','completed_fits':0})
 d=pd.read_csv(path,low_memory=False);d['source_row']=np.arange(len(d));d['Age']=pd.to_numeric(d.Age,errors='coerce');d.loc[~d.Age.between(18,100),'Age']=np.nan
 for c in ['Gender','Education.2']:d[c]=d[c].map(lambda x:'missing' if pd.isna(x) else str(x))
 valid=d.Share.isin([0,1,2])&d.ResponseId.notna()&d.condName.notna()&d.condName.ne('SystemJust')
 train=d[valid&~d.country.isin(COUNTRIES)].copy();test=d[valid&d.country.isin(COUNTRIES)].copy()
 assert not set(train.ResponseId)&set(test.ResponseId);assert not d.ResponseId.dropna().duplicated().any();assert train.country.nunique()==60
 weights=train.country.map(1/train.country.value_counts());weights=weights/weights.mean();users=train.Share.isin([0,1])
 matched=set()
 for condition in sorted(test.condName.unique()):
  n=min(len(test[(test.country==c)&(test.condName==condition)]) for c in COUNTRIES)
  for c in COUNTRIES:matched.update(test[(test.country==c)&(test.condName==condition)].sample(n,random_state=SEED).source_row.tolist())
 test['balanced_subset']=test.source_row.isin(matched)
 split={'source_rows':len(d),'training_rows':len(train),'training_countries':60,'training_users':int(users.sum()),'training_category_counts':{str(k):int(v) for k,v in train.Share.value_counts().items()},'test_rows':len(test),'test_country_rows':test.country.value_counts().to_dict(),'balanced_country_rows':test[test.balanced_subset].country.value_counts().to_dict(),'new_source_participants':0,'target_country_in_training':0,'train_test_ID_overlap':0}
 save('資料分割.json',split);all_results=[]
 for name in ['Mean','Logistic','RandomForest','MLP']:
  fitted={};fit_notes=[]
  for task in ['all_binary','joint_three_class','user_gate','conditional_users']:
   subset=users if task=='conditional_users' else np.ones(len(train),dtype=bool)
   X=train.loc[subset,FEATURES];raw=train.loc[subset,'Share'].to_numpy(int)
   y=raw if task=='joint_three_class' else (raw!=2).astype(int) if task=='user_gate' else (raw==1).astype(int)
   w=weights.loc[subset];w=w/w.mean();m=make(name)
   with warnings.catch_warnings(record=True) as notes:
    warnings.simplefilter('always')
    if name=='Mean':m.fit(X,y,sample_weight=w)
    else:m.fit(X,y,model__sample_weight=w)
   p=OUT/f'{name}_{task}.joblib';joblib.dump(m,p);fits+=1;fitted[task]=m
   fit_notes.append({'task':task,'training_rows':len(X),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'warnings':sorted(set(str(v.message) for v in notes))})
   save('進行.json',{'state':'running','completed_fits':fits,'architecture':name,'task':task,'seconds':time.time()-started});print(name,task,'fit',fits,'/16',flush=True)
  probabilities={task:prob(m,test[FEATURES],1) for task,m in fitted.items()}
  gate=probabilities['user_gate'];conditional=probabilities['conditional_users'];probabilities['hurdle']=gate*conditional
  if name=='Mean':assert np.max(abs(probabilities['all_binary']-probabilities['joint_three_class']))<1e-12 and np.max(abs(probabilities['all_binary']-probabilities['hurdle']))<1e-12
  frame=test[['source_row','country','Share','balanced_subset']].copy();frame['observed_willing']=(test.Share==1).astype(int)
  for task in ['all_binary','joint_three_class','hurdle','conditional_users','user_gate']:frame['p_'+task]=probabilities[task]
  for category in [0,1,2]:frame[f'p_joint_category{category}']=prob(fitted['joint_three_class'],test[FEATURES],category)
  assert np.isfinite(frame.filter(regex='^p_').to_numpy()).all()
  assert np.max(abs(frame[[f'p_joint_category{i}' for i in range(3)]].sum(axis=1)-1))<1e-12
  frame.to_csv(OUT/f'{name}_predictions.csv',index=False);save(name+'_fit_receipts.json',fit_notes)
  for balanced in [False,True]:
   sample=frame[frame.balanced_subset] if balanced else frame
   for country,label in COUNTRIES.items():
    group=sample[sample.country==country]
    for protocol in ['all_binary','joint_three_class','hurdle','conditional_stress','conditional_users']:
     evaluation=group[group.Share.isin([0,1])] if protocol=='conditional_users' else group
     key='conditional_users' if protocol=='conditional_stress' else protocol
     y=evaluation.observed_willing.to_numpy();p=evaluation['p_'+key].to_numpy();assert ((p>=0)&(p<=1)).all()
     all_results.append({'architecture':name,'country':label,'country_code':country,'protocol':protocol,'sample':'balanced' if balanced else 'full','n':len(evaluation),**metrics(y,p)})
  save('評価.json',all_results)
 save('進行.json',{'state':'complete','completed_fits':fits,'saved_models':16,'prediction_files':4,'evaluation_rows':len(all_results),'seconds':time.time()-started,'scope':'country-coded exploratory prediction, no observed sharing behavior or market representativeness claim'})
if __name__=='__main__':main()
