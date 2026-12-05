"""Reconstruct the 36 published aggregate rows from the licensed article.

No advertisement-level observations are reconstructed or used for learning.
"""
import csv
import re
import sys
from pathlib import Path

# Install dependencies from the public requirements or R package notes.
import pymupdf

ROOT = Path(__file__).resolve().parent
COUNTRIES = {'China': '중국', 'Japan': '일본', 'South Korea': '한국'}
MEASURES = {
    2: ['body_cleaning', 'technical_cars'],
    3: ['home_setting', 'work_setting'],
    4: ['high_status_among_working', 'working_role'],
}

with (ROOT / '한중일_광고성역할_공개집계.csv').open(encoding='utf-8-sig', newline='') as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 36
by_key = {(r['country'], r['coded_character'], r['measure']): r for r in rows}
assert len(by_key) == 36
document = pymupdf.open(ROOT / '성역할광고_공개논문.pdf')
checked = 0
for table, measures in MEASURES.items():
    text = document[table + 4].get_text()
    for country, label in COUNTRIES.items():
        block = text.split('\n' + country + '\n', 1)[1].split('χ2', 1)[0]
        counts = [int(n) for n in re.findall(r'(\d+)\s*\(\s*\d+\s*%\s*\)', block)]
        assert len(counts) == 8
        for index, measure in enumerate(measures):
            for sex_index, sex in enumerate(['남성', '여성']):
                no, yes = counts[index * 4 + sex_index * 2:index * 4 + sex_index * 2 + 2]
                row = by_key[label, sex, measure]
                assert int(row['negative_or_low']) == no
                assert int(row['positive_or_high']) == yes
                assert int(row['denominator']) == no + yes
                assert abs(float(row['rate_percent']) - 100 * yes / (no + yes)) < 1e-10
                checked += 1
assert checked == 36
print('Verified 36 aggregate rows and 72 source counts; zero model fits.')
