import csv
import json
import statistics
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREV = ROOT.parent / '12차'
OUT = ROOT / '결과'
def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

old = read(PREV / '고정_학습평가자료.csv')
new = read(ROOT / '고정_학습평가자료.csv')
old_target = [r for r in old if r['split'] == 'target_test']
target = [r for r in new if r['split'] == 'target_test']
assert target == old_target
items = ['C3_defy_aggravating', 'C3_defy_intrusion', 'C3_defy_opposite', 'C3_defy_resist']
summary, distribution = [], []
for country in sorted({r['country'] for r in target}):
    rows = [r for r in target if r['country'] == country]
    scores = [float(r['defiance']) for r in rows]
    totals = [sum(8 - int(r[k]) for k in items) for r in rows]
    for row, total in zip(rows, totals):
        assert abs(float(row['defiance']) - total/4) < 1e-12
    alpha = 4/3 * (1 - sum(statistics.variance(8-int(r[k]) for r in rows) for k in items) / statistics.variance(totals))
    summary.append({
        'country': country, 'n': len(rows), 'alpha': alpha,
        'floor_n': sum(s == 1 for s in scores),
        'ceiling_n': sum(s == 7 for s in scores),
        'floor_percent': 100*sum(s == 1 for s in scores)/len(rows),
        'ceiling_percent': 100*sum(s == 7 for s in scores)/len(rows),
        'mean_score': statistics.mean(scores),
    })
    for item in items:
        counts = Counter(8-int(r[item]) for r in rows)
        for value in range(1, 8):
            distribution.append({'country':country,'item':item,'score':value,'n':counts[value]})

previous = json.loads((PREV / '결과/評価.json').read_text(encoding='utf-8'))
current = json.loads((OUT / '評価.json').read_text(encoding='utf-8'))
index = {(r['model'],r['country'],r['subset']):r for r in previous}
comparisons = []
for row in current:
    earlier = index[row['model'], row['country'], row['subset']]
    assert row['n'] == earlier['n']
    comparisons.append({
        'model':row['model'],'country':row['country'],'subset':row['subset'],'n':row['n'],
        'round12_rmse':earlier['rmse'],'round13_rmse':row['rmse'],
        'delta_13_minus_12':row['rmse']-earlier['rmse'],
        'round13_r2':row['r2'],
    })

(OUT / '測定分布.json').write_text(json.dumps({'summaries':summary,'item_distributions':distribution,'formal_measurement_invariance_test':False,'sampling_weights_applied':False},ensure_ascii=False,indent=2),encoding='utf-8')
(OUT / '除外範囲_比較.json').write_text(json.dumps(comparisons,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False))
print(json.dumps([r for r in comparisons if r['subset']=='full' and r['model']=='MLP'],ensure_ascii=False))
