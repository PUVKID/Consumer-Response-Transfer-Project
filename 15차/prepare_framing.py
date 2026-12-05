import collections,csv,datetime,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
S=ROOT.parent/'11차'
def read(p):
    with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
people={r['unique_id']:r for r in read(S/'참가자_선택필드.csv')}
general=collections.defaultdict(dict);conflicts=set()
for r in read(S/'一般설문_나이동의학력_선택필드.csv'):
    if r['item_name']not in ['C0_age','C0_consent_form','C0_consent_form_ZPID']:continue
    uid,k,v=r['unique_id'],r['item_name'],r['answer']
    if k in general[uid]and general[uid][k]!=v:conflicts.add(uid)
    general[uid][k]=v
numeric=read(ROOT/'프레이밍_선택수치.csv');study=collections.defaultdict(dict);duplicates=set()
for r in numeric:
    uid,k=r['unique_id'],r['item_name']
    if k in study[uid]:duplicates.add(uid)
    study[uid][k]=r
exposure=collections.defaultdict(list)
for r in read(ROOT/'메시지_표시점검.csv'):exposure[r['unique_id']].append(r)
excluded=collections.Counter();out=[]
for uid,a in study.items():
    person=people.get(uid)
    if not person:excluded['participant_unmatched']+=1;continue
    if uid in duplicates or uid in conflicts:excluded['repeated_or_conflicting_records']+=1;continue
    consent=[general[uid].get(k,'')for k in ['C0_consent_form','C0_consent_form_ZPID']]
    if '1'not in consent or '2'in consent:excluded['consent_not_confirmed']+=1;continue
    try:age=float(general[uid].get('C0_age',''))
    except ValueError:excluded['age_invalid']+=1;continue
    if not 18<=age<=100:excluded['age_range']+=1;continue
    if person['duplicates']!='FALSE':excluded['source_duplicate_flag']+=1;continue
    country=person['country']
    if not re.fullmatch(r'.+ - [A-Z]{3}',country):excluded['country_missing_or_ambiguous']+=1;continue
    group=a.get('C1_group',{}).get('answer','');answer=a.get('C1_infoseeking',{}).get('answer','')
    if group not in ['1','2','3','4','5','6']or answer not in ['1','2']:excluded['group_or_outcome_invalid']+=1;continue
    group=int(group);frame='gain'if group<=3 else'loss';version=(group-1)%3+1
    er=exposure[uid];expected=f'C1_instruct_{frame}_v{version}_infoseeking'
    if len(er)!=1 or er[0]['item_name']!=expected:excluded['message_note_mismatch']+=1;continue
    out.append({'unique_id':uid,'country':country,'age':age,'gender':person['gender']if person['gender']not in['','NA']else'missing','group':group,'frame':frame,'version':str(version),'selected_yes':int(answer=='1'),'language':a['C1_infoseeking']['language']})
counts=collections.Counter(r['country']for r in out)
targets=['Korea (the Republic of) - KOR','China - CHN','Japan - JPN']
excluded_codes={'KOR','JPN','CHN','HKG','MAC','TWN','PRK'}
train={c for c,n in counts.items()if n>=30 and c[-3:]not in excluded_codes}
eligible=[r for r in out if r['country']in train or r['country']in targets]
for r in eligible:r.update(split='target_test'if r['country']in targets else'foreign_train',balanced=False)
minima={g:min(sum(r['country']==c and r['group']==g for r in eligible)for c in targets)for g in range(1,7)}
for c in targets:
    for g,n in minima.items():
        rr=[r for r in eligible if r['country']==c and r['group']==g];rr.sort(key=lambda r:hashlib.sha256(('20261215:'+r['unique_id']).encode()).hexdigest())
        for r in rr[:n]:r['balanced']=True
assert len({r['unique_id']for r in eligible})==len(eligible)
path=ROOT/'고정_프레이밍_학습평가자료.csv';assert not path.exists()
with path.open('w',encoding='utf-8-sig',newline='')as f:
    w=csv.DictWriter(f,fieldnames=eligible[0]);w.writeheader();w.writerows(eligible)
previous={r['unique_id']for r in read(ROOT.parent/'13차/고정_학습평가자료.csv')}
receipt={'created_at':datetime.datetime.now().astimezone().isoformat(),'eligible_before_country_threshold':len(out),'train_n':sum(r['split']=='foreign_train'for r in eligible),'train_country_codes':len(train),'target_n':{c:counts[c]for c in targets},'balanced_each':sum(minima.values()),'balanced_six_groups':minima,'exclusions':dict(excluded),'sample_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'response_people_not_in_round13':sum(r['unique_id']not in previous for r in eligible),'overlap_with_round13':sum(r['unique_id']in previous for r in eligible),'newly_recruited_participants':0,'target_language_counts':{c:dict(collections.Counter(r['language']for r in eligible if r['country']==c))for c in targets},'country_position_not_residence_verification':True}
(ROOT/'학습전_분할검증.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(receipt,ensure_ascii=False))
