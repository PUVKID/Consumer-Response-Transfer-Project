import collections
import csv
import datetime
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / '11차'
TARGETS = ['Korea (the Republic of) - KOR', 'China - CHN', 'Japan - JPN']
ITEMS = ['C3_defy_aggravating', 'C3_defy_intrusion', 'C3_defy_opposite', 'C3_defy_resist']

def read(name):
    with (SOURCE / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

people = {x['unique_id']: x for x in read('참가자_선택필드.csv')}
general = collections.defaultdict(dict)
conflicts = set()
for row in read('一般설문_나이동의학력_선택필드.csv'):
    name = row['item_name']
    if name not in ['C0_age', 'C0_consent_form', 'C0_consent_form_ZPID']:
        continue
    uid, value = row['unique_id'], row['answer']
    if name in general[uid] and general[uid][name] != value:
        conflicts.add(uid)
    general[uid][name] = value

study = collections.defaultdict(dict)
for row in read('研究3_수치응답_선택필드.csv'):
    if row['answer_numeric']:
        study[row['unique_id']][row['item_name']] = float(row['answer_numeric'])

exclusions = collections.Counter()
rows = []
for uid, response in study.items():
    person = people.get(uid)
    if not person:
        exclusions['participant_unmatched'] += 1
        continue
    if uid in conflicts:
        exclusions['conflicting_age_or_consent'] += 1
        continue
    consent = [general[uid].get(k, '') for k in ['C0_consent_form', 'C0_consent_form_ZPID']]
    if '1' not in consent or '2' in consent:
        exclusions['explicit_consent_not_confirmed'] += 1
        continue
    try:
        age = float(general[uid].get('C0_age', ''))
    except ValueError:
        exclusions['age_missing_or_invalid'] += 1
        continue
    if not 18 <= age <= 100:
        exclusions['age_outside_18_100'] += 1
        continue
    if person['duplicates'] != 'FALSE':
        exclusions['source_duplicate_flag'] += 1
        continue
    if not re.fullmatch(r'.+ - [A-Z]{3}', person['country']):
        exclusions['country_missing_or_ambiguous'] += 1
        continue
    if response.get('C3_group') not in [1, 2, 3] or not all(response.get(k) in range(1, 8) for k in ITEMS):
        exclusions['outcome_or_group_incomplete'] += 1
        continue
    rows.append({
        'unique_id': uid, 'country': person['country'], 'age': age,
        'gender': person['gender'] if person['gender'] not in ['', 'NA'] else 'missing',
        'group': int(response['C3_group']),
        'defiance': 8 - sum(response[k] for k in ITEMS) / 4,
        **{k: int(response[k]) for k in ITEMS},
    })

country_n = collections.Counter(x['country'] for x in rows)
train_countries = {c for c, n in country_n.items() if c not in TARGETS and n >= 30}
eligible = [x for x in rows if x['country'] in train_countries or x['country'] in TARGETS]
assert len({x['unique_id'] for x in eligible}) == len(eligible)
for row in eligible:
    row['split'] = 'target_test' if row['country'] in TARGETS else 'foreign_train'
    row['balanced'] = False
minima = {g: min(sum(x['country'] == c and x['group'] == g for x in eligible) for c in TARGETS) for g in [1, 2, 3]}
for country in TARGETS:
    for group, n in minima.items():
        candidates = [x for x in eligible if x['country'] == country and x['group'] == group]
        candidates.sort(key=lambda x: hashlib.sha256(('20261203:' + x['unique_id']).encode()).hexdigest())
        for row in candidates[:n]:
            row['balanced'] = True
output = ROOT / '고정_학습평가자료.csv'
with output.open('w', encoding='utf-8-sig', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=eligible[0])
    writer.writeheader()
    writer.writerows(eligible)
receipt = {
    'created_at': datetime.datetime.now().isoformat(),
    'eligible_before_country_threshold': len(rows),
    'train_n': sum(x['split'] == 'foreign_train' for x in eligible),
    'train_countries': len(train_countries),
    'target_n': {c: country_n[c] for c in TARGETS},
    'balanced_each': sum(minima.values()), 'balanced_conditions': minima,
    'sequential_exclusions': dict(exclusions),
    'input_fields': ['age', 'gender', 'group'],
    'consent': 'At least one consent-form variant equals 1 and none equals 2; Korean original questionnaire confirms both choice1=yes.',
    'context_omitted': 'Questionnaire order is baseline-first but recorded shown-relative times did not establish consistent pre-exposure timing; omitted before fitting.',
    'education_omitted': 'Cross-language harmonization not sufficiently verified.',
    'dataset_sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
    'new_model_fits': 0,
}
(ROOT / '학습전_자료분할검증.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(receipt, ensure_ascii=False))
