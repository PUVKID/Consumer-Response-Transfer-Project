from pathlib import Path
import csv,json,math,hashlib
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'결과';PREV=ROOT.parent/'5차/전이분석'
def main():
 results=json.loads((OUT/'評価.json').read_text('utf-8'));offsets=json.loads((OUT/'補正値.json').read_text('utf-8'))
 checked=[]
 for name in ['Mean','Ridge','RandomForest','MLP']:
  old={int(v['row_index']):v for v in csv.DictReader((PREV/(name+'_heldout_predictions.csv')).open(encoding='utf-8'))}
  rows=list(csv.DictReader((OUT/(name+'_predictions.csv')).open(encoding='utf-8')))
  assert len(rows)==1746 and len({v['row_index'] for v in rows})==1746
  for country in ['Southkorea','China','Japan']:
   group=[v for v in rows if v['country_code']==country];cal=[v for v in group if v['role']=='calibration'];test=[v for v in group if v['role']=='test'];assert len(cal)==116 and len(test)==466
   assert not {v['row_index'] for v in cal}&{v['row_index'] for v in test}
   shift=sum(float(v['observed'])-float(v['frozen_prediction']) for v in cal)/len(cal)
   saved=next(v for v in offsets if v['model']==name and v['country_code']==country);assert abs(shift-saved['offset'])<1e-12
   for v in group:
    original=old[int(v['row_index'])];assert original['balanced_subset']=='True';assert original['country_code']==country
    assert abs(float(original['observed'])-float(v['observed']))<1e-12 and abs(float(original['predicted'])-float(v['frozen_prediction']))<1e-12
    assert abs(float(v['adjusted_prediction'])-(float(v['frozen_prediction'])+shift))<1e-12
   for mode,col in [('frozen','frozen_prediction'),('mean_offset','adjusted_prediction')]:
    ys=[float(v['observed']) for v in test];ps=[float(v[col]) for v in test];err=[p-y for p,y in zip(ps,ys)];n=len(test);mean=sum(ys)/n
    stats={'mae':sum(abs(v) for v in err)/n,'rmse':math.sqrt(sum(v*v for v in err)/n),'r2':1-sum(v*v for v in err)/sum((y-mean)**2 for y in ys),'mean_bias':sum(err)/n}
    saved=next(v for v in results if v['model']==name and v['country_code']==country and v['mode']==mode)
    for k,v in stats.items():assert abs(v-saved[k])<1e-11
    checked.append({'model':name,'country_code':country,'mode':mode,'n':n})
 proof={'state':'verified','metric_rows':len(checked),'calibration_and_evaluation_disjoint':True,'offsets_reconstructed_from_calibration_only':12,'previous_predictions_matched':True,'calibration_n_per_country':116,'evaluation_n_per_country':466,'new_global_model_fits':0,'new_response_records':0,'arithmetic':'stdlib csv/math, 1e-11 tolerance','bootstrap_interval_scope':'conditional on original global models and chosen split, calibration and test sampled separately by condition','independent_external_reviewer':False,'script_sha256':hashlib.sha256((ROOT/'calibrate.py').read_bytes()).hexdigest()}
 (OUT/'재계산검증.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2),'utf-8');print(json.dumps(proof,ensure_ascii=False))
if __name__=='__main__':main()
