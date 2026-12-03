import collections,csv,hashlib,io,json,math,statistics,sys,zipfile
from pathlib import Path
# Install dependencies from the public requirements or R package notes.
import joblib
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'결과';SOURCE=ROOT.parent/'11차'
def read(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
plan=load(ROOT/'학습전_고정설계.json');split=load(ROOT/'학습전_분할검증.json')
path=ROOT/'고정_프레이밍_학습평가자료.csv'
assert hashlib.sha256(path.read_bytes()).hexdigest()==split['sample_sha256']==plan['sample_sha256']
data=read(path);test=[r for r in data if r['split']=='target_test'];train=[r for r in data if r['split']=='foreign_train']
assert len(train)==13998 and len(test)==1770 and len({r['unique_id']for r in data})==len(data)
assert not {r['unique_id']for r in train}&{r['unique_id']for r in test}
assert not {r['country'][-3:]for r in train}&set(plan['holdout_codes'])
assert len({r['country']for r in train})==47
# Independently compare every selected two-item record with the original ZIP.
selected=read(ROOT/'프레이밍_선택수치.csv');position=0
meta=load(ROOT/'공식_연구1_파일메타데이터.json')['data']['attributes']
assert hashlib.sha256((ROOT/'공식_연구1_원자료.zip').read_bytes()).hexdigest()==meta['extra']['hashes']['sha256']
with zipfile.ZipFile(ROOT/'공식_연구1_원자료.zip')as z,z.open('study1_data.csv')as f:
    for r in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig')):
        if r['item_name']not in ['C1_group','C1_infoseeking']:continue
        assert selected[position]=={k:r[k]for k in ['unique_id','item_name','answer','language']}
        position+=1
assert position==len(selected)==34505
source=collections.defaultdict(dict);dupes=set()
for r in selected:
    uid,k=r['unique_id'],r['item_name']
    if k in source[uid]:dupes.add(uid)
    source[uid][k]=r
people={r['unique_id']:r for r in read(SOURCE/'참가자_선택필드.csv')}
general=collections.defaultdict(dict)
for r in read(SOURCE/'一般설문_나이동의학력_선택필드.csv'):
    if r['item_name']in ['C0_age','C0_consent_form','C0_consent_form_ZPID']:general[r['unique_id']][r['item_name']]=r['answer']
for r in data:
    uid=r['unique_id'];assert uid not in dupes
    assert r['country']==people[uid]['country']and people[uid]['duplicates']=='FALSE'
    assert float(r['age'])==float(general[uid]['C0_age'])and 18<=float(r['age'])<=100
    consent=[general[uid].get(k,'')for k in ['C0_consent_form','C0_consent_form_ZPID']]
    assert '1'in consent and '2'not in consent
    assert int(r['selected_yes'])==int(source[uid]['C1_infoseeking']['answer']=='1')
    assert int(r['group'])==int(source[uid]['C1_group']['answer'])
    assert r['frame']==('gain'if int(r['group'])<=3 else'loss')
    assert int(r['version'])==(int(r['group'])-1)%3+1
pred=read(OUT/'전체_평가예측.csv');assert len(pred)==len(test)
for a,b in zip(test,pred):
    for k in ['unique_id','country','group','balanced','selected_yes']:assert a[k]==b[k]
metrics=load(OUT/'평가.json');assert len(metrics)==42
def calc(rr,key):
    y=[int(r['selected_yes'])for r in rr];p=[float(r[key])for r in rr]
    assert all(math.isfinite(v)and 0<=v<=1 for v in p)
    q=[min(1-1e-15,max(1e-15,v))for v in p]
    return {'brier':statistics.mean((a-b)**2 for a,b in zip(p,y)),
            'log_loss':-statistics.mean(b*math.log(a)+(1-b)*math.log(1-a)for a,b in zip(q,y)),
            'mean_bias':statistics.mean(a-b for a,b in zip(p,y)),
            'observed_rate':statistics.mean(y),'predicted_rate':statistics.mean(p)}
for m in metrics:
    rr=[r for r in pred if r['country']==m['country']and(m['subset']=='full'or r['balanced']=='True')]
    assert len(rr)==m['n']
    for k,v in calc(rr,m['key']).items():assert abs(v-m[k])<1e-12
receipts=load(OUT/'학습영수증.json');assert len(receipts)==7
dd=pd.read_csv(path,dtype={'version':str,'gender':str,'frame':str});tr=dd[dd.split=='foreign_train'];te=dd[dd.split=='target_test']
for r in receipts:
    modelpath=OUT/(r['key']+'.joblib');assert hashlib.sha256(modelpath.read_bytes()).hexdigest()==r['sha256']
    m=joblib.load(modelpath);prob=m.predict_proba(te[r['features']])[:,list(m.classes_).index(1)]
    assert max(abs(a-float(b[r['key']]))for a,b in zip(prob,pred))<1e-12
    if r['key']!='Mean_shared':assert abs(m.named_steps['prep'].named_transformers_['age'].mean_[0]-statistics.mean(float(x['age'])for x in train))<1e-12
rates=collections.defaultdict(list)
for r in train:rates[r['country']].append(int(r['selected_yes']))
weighted=statistics.mean(statistics.mean(v)for v in rates.values())
assert all(abs(float(r['Mean_shared'])-weighted)<1e-12 for r in pred)
changes=load(OUT/'프레이밍_추가가치_구간.json');assert len(changes)==18
for r in changes:
    a=next(m for m in metrics if m['model']==r['model']and m['variant']=='base'and m['country']==r['country']and m['subset']==r['subset'])
    b=next(m for m in metrics if m['model']==r['model']and m['variant']=='frame'and m['country']==r['country']and m['subset']==r['subset'])
    assert abs(b['brier']-a['brier']-r['delta_brier_frame_minus_base'])<1e-12
    assert r['low']<=r['high']
receipt={'state':'verified','source_numeric_rows_compared':34505,'eligible_rows_source_checked':len(data),'metrics_standard_library_recomputed':42,'model_hash_reload_prediction_checks':7,'paired_brier_point_differences_recomputed':18,'bootstrap_intervals_independently_recomputed':False,'target_training_overlap':0,'external_researcher_review':False,'sample_sha256':split['sample_sha256']}
(OUT/'별도검증.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(receipt,ensure_ascii=False));print('Full-sample added-frame changes:',json.dumps([r for r in changes if r['subset']=='full'],ensure_ascii=False));print('Fit notes:',json.dumps(receipts,ensure_ascii=False))
