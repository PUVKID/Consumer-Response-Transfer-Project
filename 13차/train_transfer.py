import os
os.environ['OMP_NUM_THREADS'] = '2'
os.environ['MKL_NUM_THREADS'] = '2'
import sys
# Install dependencies from the public requirements or R package notes.
import datetime
import hashlib
import json
import time
import warnings
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
OUT = ROOT / '결과'
OUT.mkdir(exist_ok=True)
source = ROOT / '고정_학습평가자료.csv'
data = pd.read_csv(source, dtype={'unique_id': str, 'gender': str, 'group': str})
assert data.unique_id.is_unique
train = data[data.split == 'foreign_train'].copy()
test = data[data.split == 'target_test'].copy()
assert set(train.country).isdisjoint(set(test.country))
assert set(train.unique_id).isdisjoint(set(test.unique_id))
assert len(train) == 16142 and len(test) == 1789
features = ['age', 'gender', 'group']
weights = train.country.map(len(train) / (train.country.nunique() * train.country.value_counts())).to_numpy()
assert np.isclose(weights.mean(), 1)
models = {
    'Mean': DummyRegressor(strategy='mean'),
    'Ridge': Ridge(alpha=10),
    'RandomForest': RandomForestRegressor(n_estimators=100, max_depth=10, min_samples_leaf=50, random_state=20261203, n_jobs=2),
    'MLP': MLPRegressor(hidden_layer_sizes=(32, 16), alpha=1, learning_rate_init=.001, max_iter=300, early_stopping=True, n_iter_no_change=20, random_state=20261203),
}
receipts, metrics = [], []
for name, estimator in models.items():
    preprocessing = ColumnTransformer([
        ('age', StandardScaler(), ['age']),
        ('categories', OneHotEncoder(handle_unknown='ignore', sparse_output=False), ['gender', 'group']),
    ])
    pipeline = Pipeline([('preprocessing', preprocessing), ('model', estimator)])
    start = time.time()
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter('always')
        pipeline.fit(train[features], train.defiance, model__sample_weight=weights)
    prediction = pipeline.predict(test[features])
    assert np.isfinite(prediction).all()
    prediction_frame = test[['unique_id', 'country', 'balanced', 'defiance']].copy()
    prediction_frame['prediction'] = prediction
    prediction_frame.to_csv(OUT / (name + '_predictions.csv'), index=False, encoding='utf-8-sig')
    model_path = OUT / (name + '.joblib')
    joblib.dump(pipeline, model_path)
    receipts.append({
        'model': name, 'fit_completed_at': datetime.datetime.now().isoformat(),
        'elapsed_seconds': time.time() - start, 'training_n': len(train),
        'training_countries': train.country.nunique(), 'test_n': len(test),
        'features': features, 'iterations': getattr(estimator, 'n_iter_', None),
        'warnings': [str(x.message) for x in captured],
        'sha256': hashlib.sha256(model_path.read_bytes()).hexdigest(),
        'out_of_scale_predictions': int(((prediction < 1) | (prediction > 7)).sum()),
    })
    for subset, frame in [('full', prediction_frame), ('balanced', prediction_frame[prediction_frame.balanced])]:
        for country, group in frame.groupby('country'):
            y, p = group.defiance.to_numpy(), group.prediction.to_numpy()
            errors = p - y
            sse = np.sum(errors ** 2)
            denominator = np.sum((y - y.mean()) ** 2)
            metrics.append({
                'model': name, 'subset': subset, 'country': country, 'n': len(group),
                'mae': float(np.abs(errors).mean()), 'rmse': float(np.sqrt(np.mean(errors**2))),
                'r2': float(1 - sse / denominator), 'mean_bias': float(errors.mean()),
                'observed_mean': float(y.mean()), 'predicted_mean': float(p.mean()),
            })
    (OUT / '進行.json').write_text(json.dumps({'stage': 'running', 'completed_fits': len(receipts), 'planned_fits': 4}, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(receipts[-1], ensure_ascii=False), flush=True)
payload = {'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(), 'sklearn_version': sklearn.__version__, 'numpy_version': np.__version__, 'fit_receipts': receipts}
(OUT / '適合記録.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
(OUT / '評価.json').write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding='utf-8')
(OUT / '進行.json').write_text(json.dumps({'stage': 'complete', 'completed_fits': 4, 'planned_fits': 4, 'metric_rows': len(metrics)}, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(metrics, ensure_ascii=False), flush=True)
