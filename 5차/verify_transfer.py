"""Recompute all held-out statistics using stdlib, independent of sklearn metrics."""
from pathlib import Path
import csv,json,math,hashlib,openpyxl
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'전이분석'
def main():
 progress=json.loads((OUT/'進行.json').read_text('utf-8'));assert progress['state']=='complete'
 results=json.loads((OUT/'評価.json').read_text('utf-8'));split=json.loads((OUT/'資料分割.json').read_text('utf-8'))
 w=openpyxl.load_workbook(ROOT/'data63.xlsx',read_only=True,data_only=True);it=iter(w.worksheets[0].values);headers=next(it);source=list(it)
 col={k:headers.index(k) for k in headers};verified=[]
 for name in ['Mean','Ridge','RandomForest','MLP']:
  path=OUT/(name+'_heldout_predictions.csv');rows=list(csv.DictReader(path.open(encoding='utf-8')))
  assert len(rows)==2730 and len({v['row_index'] for v in rows})==2730
  for v in rows:
   original=source[int(v['row_index'])]
   assert original[col['Country']]==v['country_code']
   assert original[col['condName']]!='SystemJust'
   assert original[col['WEPTcc']]==float(v['observed'])
   assert math.isfinite(float(v['predicted']))
  for saved in [v for v in results if v['model']==name]:
   chosen=[v for v in rows if v['country_code']==saved['country_code'] and (saved['sample']=='full' or v['balanced_subset']=='True')]
   n=len(chosen);assert n==saved['n'];y=[float(v['observed']) for v in chosen];p=[float(v['predicted']) for v in chosen];err=[b-a for a,b in zip(y,p)];mean=sum(y)/n
   calc={'mae':sum(abs(e) for e in err)/n,'rmse':math.sqrt(sum(e*e for e in err)/n),'r2':1-sum(e*e for e in err)/sum((a-mean)**2 for a in y),'mean_bias':sum(err)/n}
   for k,value in calc.items():assert abs(value-saved[k])<1e-11,(saved,k,value)
   verified.append({'model':name,'country_code':saved['country_code'],'sample':saved['sample'],'n':n})
  receipt=json.loads((OUT/(name+'_fit_receipt.json')).read_text('utf-8'));assert hashlib.sha256((OUT/(name+'.joblib')).read_bytes()).hexdigest()==receipt['model_sha256']
 # Reconstruct the training set using original source values, not the stored split count.
 targets={'Southkorea','China','Japan'};train=[]
 for i,row in enumerate(source):
  country=row[col['Country']];y=row[col['WEPTcc']];cond=row[col['condName']];ident=row[col['ResponseId']]
  valid=isinstance(y,(int,float)) and 0<=y<=8 and cond not in (None,'NA','SystemJust') and ident not in (None,'NA','')
  if valid and country not in targets:train.append((i,country,ident))
 assert len(train)==split['training_n']==51022
 assert len({v[1] for v in train})==60
 heldout={int(v['row_index']) for v in rows};assert not heldout&{v[0] for v in train}
 result={'state':'verified','evaluation_rows':len(verified),'source_matched_prediction_rows_per_model':2730,'training_rows_reconstructed':len(train),'training_country_codes':60,'target_country_rows_in_training':0,'train_test_row_overlap':0,'arithmetic':'24 rows × MAE/RMSE/R2/mean-bias, stdlib csv/math, tolerance 1e-11','model_hashes_verified':4,'independent_external_reviewer':False,'source_and_analysis_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'data63.xlsx',ROOT/'transfer_analysis.py',ROOT/'verify_transfer.py']}}
 (OUT/'재계산검증.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf-8');print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
