"""Exploratory country-code holdout; not market-representative or causal."""
from pathlib import Path
import sys,json,time,hashlib,warnings
# Install dependencies from the public requirements or R package notes.
import numpy as np
import pandas as pd
import openpyxl,joblib
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor

ROOT=Path(__file__).resolve().parent;OUT=ROOT/'전이분석';OUT.mkdir(exist_ok=True)
SEED=20261205;TARGETS={'Southkorea':'한국','China':'중국','Japan':'일본'}
def save(name,value):
 (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False),'utf-8')
def prep():
 return ColumnTransformer([('age',Pipeline([('impute',SimpleImputer(strategy='median')),('scale',StandardScaler())]),['Age']),('category',OneHotEncoder(handle_unknown='ignore',sparse_output=False),['Gender','Edu','condName'])])
def models():
 return {'Mean':DummyRegressor(strategy='mean'),'Ridge':Pipeline([('prep',prep()),('model',Ridge(alpha=10))]),'RandomForest':Pipeline([('prep',prep()),('model',RandomForestRegressor(n_estimators=100,max_depth=10,min_samples_leaf=100,random_state=SEED,n_jobs=2))]),'MLP':Pipeline([('prep',prep()),('model',MLPRegressor(hidden_layer_sizes=(32,16),activation='relu',alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED))])}
def main():
 start=time.time()
 save('固定分析設定.json',{'seed':SEED,'target':'WEPTcc, 0–8 completed effort-task pages, not purchase','features':['Age','Gender','Edu','condName'],'excluded':['all target countries from training','SystemJust condition globally','missing IDs','missing condition','invalid target','political orientation','income','SES','all attitude/outcome columns','timers','ResponseId as feature','Country as feature'],'weight':'training countries equal total weight; all training rows retained within country','models':'Mean; Ridge alpha10; RF100 max_depth10 min_leaf100; MLP32,16 alpha1 max_iter300 early_stopping20','evaluation':'all three country codes completely held out; full data and fixed condition-matched subsample; no tuning on these results','scope':'exploratory, already inspected outcome distributions; not preregistered or independent external study; Country provenance inconsistency remains','stop_rule':'one frozen run, no optimize-until-positive'})
 book=openpyxl.load_workbook(ROOT/'data63.xlsx',read_only=True,data_only=True);it=iter(book.worksheets[0].values);headers=next(it);d=pd.DataFrame(it,columns=headers).replace({'NA':np.nan})
 d['row_index']=np.arange(len(d));d['WEPTcc']=pd.to_numeric(d.WEPTcc,errors='coerce');d['Age']=pd.to_numeric(d.Age,errors='coerce');d.loc[~d.Age.between(18,100),'Age']=np.nan
 for c in ['Gender','Edu']:d[c]=d[c].map(lambda v:'missing' if pd.isna(v) else str(v))
 valid=d.WEPTcc.between(0,8)&d.condName.notna()&d.ResponseId.notna()&(d.condName!='SystemJust')
 train=d.loc[valid&~d.Country.isin(TARGETS)].copy();test=d.loc[valid&d.Country.isin(TARGETS)].copy()
 assert not set(train.ResponseId)&set(test.ResponseId)
 assert not train.Country.isin(TARGETS).any()
 assert not d.loc[d.ResponseId.notna(),'ResponseId'].duplicated().any()
 weights=train.Country.map(1/train.Country.value_counts());weights=weights/weights.mean()
 features=['Age','Gender','Edu','condName'];matched=[]
 for condition in sorted(test.condName.unique()):
  n=min(len(test[(test.Country==c)&(test.condName==condition)]) for c in TARGETS)
  for c in TARGETS:matched.extend(test[(test.Country==c)&(test.condName==condition)].sample(n,random_state=SEED).row_index.tolist())
 matched=set(matched);assert len(matched)==1746
 save('資料分割.json',{'source_n':len(d),'training_n':len(train),'training_country_codes':int(train.Country.nunique()),'training_country_counts':train.Country.value_counts().to_dict(),'heldout_n':test.Country.value_counts().to_dict(),'matched_n':test[test.row_index.isin(matched)].Country.value_counts().to_dict(),'overlap_ids':0,'sample_size_caveat':'balanced is a subset, not extra participants'})
 results=[]
 for name,model in models().items():
  with warnings.catch_warnings(record=True) as caught:
   warnings.simplefilter('always')
   if name=='Mean':model.fit(train[features],train.WEPTcc,sample_weight=weights)
   else:model.fit(train[features],train.WEPTcc,model__sample_weight=weights)
  pred=model.predict(test[features]);assert np.isfinite(pred).all()
  model_path=OUT/(name+'.joblib');joblib.dump(model,model_path)
  table=pd.DataFrame({'row_index':test.row_index,'country_code':test.Country,'observed':test.WEPTcc,'predicted':pred,'balanced_subset':test.row_index.isin(matched)})
  table.to_csv(OUT/(name+'_heldout_predictions.csv'),index=False)
  for balanced in [False,True]:
   sample=table.loc[table.balanced_subset] if balanced else table
   for c,label in TARGETS.items():
    rows=sample.loc[sample.country_code==c];y=rows.observed.to_numpy();p=rows.predicted.to_numpy();err=p-y
    results.append({'model':name,'country':label,'country_code':c,'sample':'balanced' if balanced else 'full','n':len(rows),'mae':float(np.mean(np.abs(err))),'rmse':float(np.sqrt(np.mean(err**2))),'r2':float(1-np.sum(err**2)/np.sum((y-y.mean())**2)),'mean_bias':float(err.mean()),'outside_0_8':int(((p<0)|(p>8)).sum())})
  save('評価.json',results);save('進行.json',{'state':'running','last_model':name,'completed_models':len(results)//6,'seconds':time.time()-start})
  save(name+'_fit_receipt.json',{'model_sha256':hashlib.sha256(model_path.read_bytes()).hexdigest(),'warnings':sorted(set(str(v.message) for v in caught)),'n_iter':int(model.named_steps['model'].n_iter_) if name=='MLP' else None})
  print(name,'completed',flush=True)
 save('進行.json',{'state':'complete','fits':4,'saved_models':4,'prediction_files':4,'result_rows':len(results),'seconds':time.time()-start,'domestic_market_generalization_verified':False})
if __name__=='__main__':main()
