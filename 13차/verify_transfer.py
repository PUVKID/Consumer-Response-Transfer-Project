import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / '결과'
def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

source_path = ROOT / '고정_학습평가자료.csv'
source = read(source_path)
by_id = {r['unique_id']: r for r in source}
assert len(by_id) == len(source)
training = [r for r in source if r['split'] == 'foreign_train']
target = [r for r in source if r['split'] == 'target_test']
assert len(training) == 16142 and len(target) == 1789
assert len({r['country'] for r in training}) == 48
assert {r['country'] for r in training}.isdisjoint({r['country'] for r in target})
assert {r['unique_id'] for r in training}.isdisjoint({r['unique_id'] for r in target})
people = {r['unique_id']: r for r in read(ROOT.parent / '11차' / '참가자_선택필드.csv')}
general = {}
for row in read(ROOT.parent / '11차' / '一般설문_나이동의학력_선택필드.csv'):
    if row['item_name'] in ['C0_age', 'C0_consent_form', 'C0_consent_form_ZPID']:
        general.setdefault(row['unique_id'], {})[row['item_name']] = row['answer']
for row in source:
    uid = row['unique_id']
    assert row['country'] == people[uid]['country']
    assert people[uid]['duplicates'] == 'FALSE'
    assert float(row['age']) == float(general[uid]['C0_age'])
    assert 18 <= float(row['age']) <= 100
    consent = [general[uid].get(k) for k in ['C0_consent_form', 'C0_consent_form_ZPID']]
    assert '1' in consent and '2' not in consent

receipt = json.loads((OUT / '適合記録.json').read_text(encoding='utf-8'))
assert hashlib.sha256(source_path.read_bytes()).hexdigest() == receipt['source_sha256']
predictions = {}
for fit in receipt['fit_receipts']:
    name = fit['model']
    assert hashlib.sha256((OUT / (name + '.joblib')).read_bytes()).hexdigest() == fit['sha256']
    rows = read(OUT / (name + '_predictions.csv'))
    assert len(rows) == len(target)
    assert {r['unique_id'] for r in rows} == {r['unique_id'] for r in target}
    for row in rows:
        assert row['country'] == by_id[row['unique_id']]['country']
        assert float(row['defiance']) == float(by_id[row['unique_id']]['defiance'])
        assert row['balanced'] == by_id[row['unique_id']]['balanced']
    predictions[name] = rows

metrics = json.loads((OUT / '評価.json').read_text(encoding='utf-8'))
for metric in metrics:
    rows = [r for r in predictions[metric['model']] if r['country'] == metric['country'] and (metric['subset'] == 'full' or r['balanced'] == 'True')]
    assert len(rows) == metric['n']
    y = [float(r['defiance']) for r in rows]
    p = [float(r['prediction']) for r in rows]
    mean_y, mean_p = sum(y) / len(y), sum(p) / len(p)
    sse = sum((a-b)**2 for a,b in zip(y,p))
    computed = {
        'mae': sum(abs(a-b) for a,b in zip(y,p)) / len(y),
        'rmse': math.sqrt(sse / len(y)),
        'r2': 1 - sse / sum((a-mean_y)**2 for a in y),
        'mean_bias': mean_p-mean_y,
        'observed_mean': mean_y, 'predicted_mean': mean_p,
    }
    for key, value in computed.items():
        assert abs(value-metric[key]) < 1e-11, (metric['model'], metric['country'], key)

result = {
    'metric_rows_recomputed_stdlib': len(metrics),
    'models_hash_verified': len(receipt['fit_receipts']),
    'source_matched_training_and_test_rows': len(source),
    'target_country_training_rows': 0,
    'prediction_rows_per_model': len(target),
    'age_and_consent_source_matched': True,
    'independent_external_reviewer': False,
    'model_training_uncertainty_estimated': False,
}
(OUT / '再計算検証.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False))
