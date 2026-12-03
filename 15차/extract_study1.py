import collections
import csv
import hashlib
import json
import zipfile
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parent
meta=json.loads((ROOT/'공식_연구1_파일메타데이터.json').read_text(encoding='utf-8-sig'))['data']['attributes']
archive=ROOT/'공식_연구1_원자료.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()==meta['extra']['hashes']['sha256']
numeric=[];exposure=[];counts=collections.Counter()
with zipfile.ZipFile(archive)as z,z.open('study1_data.csv')as f:
    for c in pd.read_csv(f,usecols=['unique_id','item_name','type','answer','language','displaycount','hidden'],dtype=str,keep_default_na=False,chunksize=100000):
        counts.update(c['item_name'])
        chosen=c[c['item_name'].isin(['C1_group','C1_infoseeking'])]
        for r in chosen.to_dict('records'):
            assert r['type'] in ['calculate','mc']
            assert r['answer'] in ['', '1','2','3','4','5','6']
            numeric.append({k:r[k]for k in ['unique_id','item_name','answer','language']})
        notes=c[c['item_name'].str.startswith('C1_instruct_') & c['item_name'].str.endswith('_infoseeking')]
        exposure.extend(notes[['unique_id','item_name','displaycount','hidden']].to_dict('records'))
for name,rr in [('프레이밍_선택수치.csv',numeric),('메시지_표시점검.csv',exposure)]:
    with (ROOT/name).open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.DictWriter(f,fieldnames=rr[0]);w.writeheader();w.writerows(rr)
keys=collections.Counter((r['unique_id'],r['item_name'])for r in numeric)
duplicate_keys={k for k,n in keys.items()if n>1}
duplicate_ids={k[0]for k in duplicate_keys}
with (ROOT.parent/'11차/참가자_선택필드.csv').open(encoding='utf-8-sig',newline='')as f:
    people={r['unique_id']:r for r in csv.DictReader(f)}
target_names=['Korea (the Republic of) - KOR','China - CHN','Japan - JPN']
summary=[]
for country in target_names:
    chosen=[r for r in numeric if r['item_name']=='C1_infoseeking' and people.get(r['unique_id'],{}).get('country')==country]
    summary.append({'country':country,'outcome_rows':len(chosen),'valid_answers':dict(collections.Counter(r['answer'] for r in chosen)),
       'language_codes':dict(collections.Counter(r['language']for r in chosen))})
receipt={'archive_sha256':meta['extra']['hashes']['sha256'],'source_long_rows':sum(counts.values()),'selected_numeric_rows':len(numeric),'exposure_records':len(exposure),'duplicate_uid_item_keys':len(duplicate_keys),'duplicate_ids_to_exclude_before_fit':len(duplicate_ids),'target_before_age_consent_exclusion':summary,'newly_recruited_people':0}
(ROOT/'추출검증.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(receipt,ensure_ascii=False))
