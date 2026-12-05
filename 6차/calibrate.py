"""Fixed mean-offset adaptation on equally sized country-code samples."""
from pathlib import Path
import sys,json,hashlib,time
# Install dependencies from the public requirements or R package notes.
import numpy as np
import pandas as pd
import openpyxl
ROOT=Path(__file__).resolve().parent;PREV=ROOT.parent/'5차';OUT=ROOT/'결과';OUT.mkdir(exist_ok=True)
SEED=20261206;B=2000;MODELS=['Mean','Ridge','RandomForest','MLP'];COUNTRIES={'Southkorea':'한국','China':'중국','Japan':'일본'}
def save(name,obj):
 (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False),'utf-8')
def main():
 start=time.time();verified=json.loads((PREV/'전이분석/재계산검증.json').read_text('utf-8'));assert verified['state']=='verified'
 save('固定設定.json',{'seed':SEED,'base_models':'unchanged 5차 models; no model retraining or selection','base_training_rows':51022,'base_training_countries':60,'sample':'5차 existing condition-matched subset, 582 rows per country','split':'within country and condition: SHA256 rank of seed:country:row_index; round(0.20*n) calibration, remainder evaluation','adaptation':'one offset per model and country = calibration mean(observed - frozen_prediction); no clipping','bootstrap':{'draws':B,'strata':'country × condition; calibration and test independently resampled','includes':'calibration offset and test-sample uncertainty','excludes':'global model refitting, new split or new country draws'},'scope':'exploratory follow-up designed after seeing 5차 results; not a newly blinded external test; no causal or country-market representativeness claim','stop_rule':'one fixed split and 12 mean offsets; no optimize-until-positive loop'})
 book=openpyxl.load_workbook(PREV/'data63.xlsx',read_only=True,data_only=True);it=iter(book.worksheets[0].values);headers=next(it);source=list(it);condition={i:r[headers.index('condName')] for i,r in enumerate(source)}
 tables={}
 for name in MODELS:
  path=PREV/'전이분석'/(name+'_heldout_predictions.csv');t=pd.read_csv(path);t=t[t.balanced_subset].sort_values('row_index').copy();assert len(t)==1746
  t['condition']=t.row_index.map(condition);tables[name]=t
 anchor=tables['Mean'];split={}
 for c in COUNTRIES:
  for cond,g in anchor[anchor.country_code==c].groupby('condition'):
   ids=sorted(g.row_index.tolist(),key=lambda i:hashlib.sha256(f'{SEED}:{c}:{i}'.encode()).hexdigest());n=round(.2*len(ids))
   for j,i in enumerate(ids):split[i]='calibration' if j<n else 'test'
 anchor=anchor.assign(role=anchor.row_index.map(split));anchor[['row_index','country_code','condition','role']].to_csv(OUT/'固定分割.csv',index=False)
 stats=[];offsets=[];boot_summary=[];all_predictions={m:[] for m in MODELS}
 for c,label in COUNTRIES.items():
  a=anchor[anchor.country_code==c].copy();idx=a.row_index.tolist();role=a.role.to_numpy();cal=role=='calibration';test=~cal;y=a.observed.to_numpy(float)
  assert cal.sum()==116 and test.sum()==466
  preds=np.column_stack([tables[m].set_index('row_index').loc[idx,'predicted'].to_numpy(float) for m in MODELS]);err=preds-y[:,None];offset=-err[cal].mean(axis=0)
  # Resample both the calibration and test strata; reuse draws for paired model comparisons.
  rng=np.random.default_rng(SEED+list(COUNTRIES).index(c));cal_sum=np.zeros((B,4));test_sum=np.zeros((B,4));test_squares=np.zeros((B,4))
  for cond in sorted(a.condition.unique()):
   mask=a.condition.to_numpy()==cond;ci=np.flatnonzero(mask&cal);ti=np.flatnonzero(mask&test)
   draw_cal=rng.choice(ci,size=(B,len(ci)),replace=True);draw_test=rng.choice(ti,size=(B,len(ti)),replace=True)
   ce=err[draw_cal];te=err[draw_test];cal_sum+=ce.sum(axis=1);test_sum+=te.sum(axis=1);test_squares+=(te**2).sum(axis=1)
  boot_offset=-cal_sum/cal.sum();mse_raw=test_squares/test.sum();mse_adjusted=mse_raw+2*boot_offset*(test_sum/test.sum())+boot_offset**2
  delta=np.sqrt(mse_raw)-np.sqrt(np.maximum(0,mse_adjusted))
  for k,m in enumerate(MODELS):
   p=preds[:,k];shift=float(offset[k]);offsets.append({'country':label,'country_code':c,'model':m,'offset':shift,'calibration_n':int(cal.sum()),'test_n':int(test.sum())})
   table=a[['row_index','country_code','condition','role','observed']].copy();table['frozen_prediction']=p;table['adjusted_prediction']=p+shift;all_predictions[m].append(table)
   for adjusted in [False,True]:
    prediction=(p+shift if adjusted else p)[test];target=y[test];e=prediction-target
    stats.append({'country':label,'country_code':c,'model':m,'mode':'mean_offset' if adjusted else 'frozen','n':int(test.sum()),'mae':float(np.mean(abs(e))),'rmse':float(np.sqrt(np.mean(e**2))),'r2':float(1-np.sum(e**2)/np.sum((target-target.mean())**2)),'mean_bias':float(e.mean()),'outside_0_8':int(((prediction<0)|(prediction>8)).sum())})
   point=float(np.sqrt(np.mean(err[test,k]**2))-np.sqrt(np.mean((err[test,k]+shift)**2)))
   boot_summary.append({'country':label,'model':m,'delta_rmse_frozen_minus_adjusted':point,'conditional_bootstrap_95_interval':np.quantile(delta[:,k],[.025,.975]).tolist(),'caveat':'includes stratified calibration and test resampling, conditional on frozen global models and selected split; not multiplicity-adjusted or confirmatory'})
 for m,parts in all_predictions.items():pd.concat(parts).to_csv(OUT/(m+'_predictions.csv'),index=False)
 save('補正値.json',offsets);save('評価.json',stats);save('差分不確実性.json',boot_summary)
 save('進行.json',{'state':'complete','global_model_retrained':False,'fitted_offsets':12,'calibration_rows':348,'test_rows':1398,'unique_response_records_reused':1746,'new_response_records':0,'bootstrap_draws_per_country':B,'seconds':time.time()-start})
 for v in boot_summary:print(json.dumps(v,ensure_ascii=False),flush=True)
if __name__=='__main__':main()
