"""Audit selected numeric responses against the original licensed archive."""
import collections
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
meta = json.loads((ROOT / '공식研究3_파일메타데이터.json').read_text(encoding='utf-8'))['data']
archive = ROOT / '공식研究3_분석대기.zip'
digest = hashlib.sha256()
with archive.open('rb') as stream:
    for block in iter(lambda: stream.read(2**20), b''):
        digest.update(block)
assert digest.hexdigest() == meta['attributes']['extra']['hashes']['sha256']

selected = {}
with (ROOT / '研究3_수치응답_선택필드.csv').open(encoding='utf-8-sig', newline='') as stream:
    for row in csv.DictReader(stream):
        key = row['unique_id'], row['item_name']
        assert key not in selected
        selected[key] = row['answer_numeric']

checked = set()
with zipfile.ZipFile(archive) as container, container.open('study3_data.csv') as stream:
    for row in csv.DictReader(io.TextIOWrapper(stream, encoding='utf-8-sig')):
        if row['type'] not in ['mc', 'select_one', 'calculate']:
            continue
        key = row['unique_id'], row['item_name']
        raw = row['answer']
        expected = '' if raw in ['', 'NA', 'NaN'] else str(float(raw))
        assert key in selected and selected[key] == expected
        checked.add(key)
assert checked == selected.keys()

items = ['C3_defy_aggravating', 'C3_defy_intrusion', 'C3_defy_opposite', 'C3_defy_resist']
counts = collections.Counter()
with (ROOT / '한중일_반발응답_측정점검용.csv').open(encoding='utf-8-sig', newline='') as stream:
    for row in csv.DictReader(stream):
        raw = [float(selected[row['unique_id'], item]) for item in items]
        assert all(1 <= value <= 7 for value in raw)
        assert abs(float(row['defiance_score_1to7']) - (8 - sum(raw) / 4)) < 1e-12
        assert int(row['group']) == int(float(selected[row['unique_id'], 'C3_group']))
        counts[row['country']] += 1
assert dict(counts) == {'한국': 283, '중국': 464, '일본': 1057}
result = {
    'source_sha256_verified': True,
    'numeric_cells_source_matched': len(checked),
    'all_selected_uid_item_keys_unique': True,
    'country_measurement_rows_verified': dict(counts),
    'reverse_scoring_verified': True,
    'age_and_final_training_eligibility_verified': False,
    'model_fits': 0,
    'independent_external_reviewer': False,
}
(ROOT / '수치응답_재계산검증.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False))
