from pathlib import Path
import csv,json,math,hashlib,collections,sys
# Install dependencies from the public requirements or R package notes.
import numpy as np
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'결과'
def main():
 source=list(csv.DictReader((ROOT.parent/'7차/공식정제본_선택필드.csv').open(encoding='utf-8')))
 metrics=json.loads((OUT/'評価.json').read_text('utf-8'));split=json.loads((OUT/'資料分割.json').read_text('utf-8'));countries={'southkorea','china','japan'}
 train=[];test=[]
 for i,row in enumerate(source):
  valid=row['Share'] not in ('','NA') and float(row['Share']) in [0,1,2] and row['ResponseId'] not in ('','NA') and row['condName'] not in ('','NA','SystemJust')
  if valid:(test if row['country'] in countries else train).append(i)
 assert len(train)==split['training_rows']==50868 and len(test)==2722
 assert len({source[i]['country'] for i in train})==60 and not set(train)&set(test)
 intervals=[];verified=0;hashes=0
 for name in ['Mean','Logistic','RandomForest','MLP']:
  rows=list(csv.DictReader((OUT/(name+'_predictions.csv')).open(encoding='utf-8')));assert {int(r['source_row']) for r in rows}==set(test)
  for row in rows:
   original=source[int(row['source_row'])];assert original['country']==row['country'] and float(original['Share'])==float(row['Share'])
   assert int(float(row['observed_willing']))==int(float(original['Share'])==1)
   assert abs(sum(float(row[f'p_joint_category{i}']) for i in [0,1,2])-1)<1e-12
   assert abs(float(row['p_hurdle'])-float(row['p_user_gate'])*float(row['p_conditional_users']))<1e-12
  for saved in [m for m in metrics if m['architecture']==name]:
   chosen=[r for r in rows if r['country']==saved['country_code'] and (saved['sample']=='full' or r['balanced_subset']=='True') and (saved['protocol']!='conditional_users' or float(r['Share']) in [0,1])]
   key='conditional_users' if saved['protocol']=='conditional_stress' else saved['protocol'];n=len(chosen);assert n==saved['n']
   y=[int(float(r['Share'])==1) for r in chosen];p=[float(r['p_'+key]) for r in chosen]
   assert all(0<=v<=1 and math.isfinite(v) for v in p)
   clipped=[max(1e-15,min(1-1e-15,a)) for a in p]
   logloss=-sum(b*math.log(a)+(1-b)*math.log(1-a) for a,b in zip(clipped,y))/n
   stats={'brier':sum((a-b)**2 for a,b in zip(p,y))/n,'log_loss':logloss,'mean_bias':sum(a-b for a,b in zip(p,y))/n,'observed_rate':sum(y)/n,'predicted_rate':sum(p)/n}
   for k,v in stats.items():assert abs(v-saved[k])<1e-11,(saved,k,v)
   verified+=1
  for receipt in json.loads((OUT/(name+'_fit_receipts.json')).read_text('utf-8')):
   path=OUT/f"{name}_{receipt['task']}.joblib";assert hashlib.sha256(path.read_bytes()).hexdigest()==receipt['sha256'];hashes+=1
  # Paired Brier differences for valid protocols only; same evaluation rows.
  for sample in ['full','balanced']:
   for country in sorted(countries):
    chosen=[r for r in rows if r['country']==country and (sample=='full' or r['balanced_subset']=='True')]
    # The original condition is retained in the source and used for bootstrap strata.
    groups=collections.defaultdict(list)
    for r in chosen:groups[source[int(r['source_row'])]['condName']].append(r)
    sums=np.zeros((2000,2));point=np.zeros(2);rng=np.random.default_rng(20261209)
    for condition in sorted(groups):
     group=groups[condition];y=np.array([float(r['observed_willing']) for r in group]);base=(np.array([float(r['p_all_binary']) for r in group])-y)**2
     diff=np.column_stack([base-(np.array([float(r['p_'+protocol]) for r in group])-y)**2 for protocol in ['joint_three_class','hurdle']])
     indices=rng.integers(0,len(group),size=(2000,len(group)));sums+=diff[indices].sum(axis=1);point+=diff.sum(axis=0)
    for k,protocol in enumerate(['joint_three_class','hurdle']):intervals.append({'architecture':name,'country_code':country,'sample':sample,'protocol':protocol,'delta_brier_all_binary_minus_protocol':float(point[k]/len(chosen)),'conditional_bootstrap_95_interval':np.quantile(sums[:,k]/len(chosen),[.025,.975]).tolist(),'n':len(chosen),'scope':'condition-stratified paired resampling; frozen fitted models and selected test sample; no multiplicity correction or new-country inference'})
 result={'state':'verified','metric_rows':verified,'models_hash_verified':hashes,'training_rows_reconstructed':len(train),'training_countries':60,'target_country_training_rows':0,'test_rows_source_matched':len(test),'all_probability_sums_and_hurdle_products_verified':True,'arithmetic':'stdlib csv/math Brier/logloss/mean bias/rates within 1e-11','independent_external_reviewer':False,'source_versions_pooled':False}
 (OUT/'재계산검증.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf-8');(OUT/'有効手法_差分不確実性.json').write_text(json.dumps(intervals,ensure_ascii=False,indent=2),'utf-8');print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
