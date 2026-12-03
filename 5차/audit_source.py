"""Audit the official Zenodo snapshot without treating language as a market."""
from pathlib import Path
import json, hashlib, collections, openpyxl
ROOT=Path(__file__).resolve().parent
def main():
    meta=json.loads((ROOT/'Zenodo_공식메타데이터.json').read_text('utf-8'))
    file=next(f for f in meta['files'] if f['key']=='data63.xlsx')
    data=(ROOT/file['key']).read_bytes()
    assert 'md5:'+hashlib.md5(data).hexdigest()==file['checksum']
    assert meta['metadata']['license']['id']=='cc-by-4.0'
    book=openpyxl.load_workbook(ROOT/file['key'],read_only=True,data_only=True)
    sheet=book.worksheets[0];it=iter(sheet.values);heads=next(it)
    ids=collections.Counter();countries=collections.Counter();groups={};condition_map={}
    for row in it:
        d=dict(zip(heads,row));ids[d['ResponseId']]+=1;countries[d['Country']]+=1
        if d['Country'] in ['Southkorea','China','Japan']:
            groups.setdefault(d['Country'],[]).append(d)
        condition_map.setdefault(str(d['cond']),set()).add(str(d['condName']))
    records=[]
    for country,label in [('Southkorea','한국'),('China','중국'),('Japan','일본')]:
        rows=groups[country];conditions=collections.Counter(x['condName'] for x in rows)
        records.append({'country':label,'source_code':country,'rows':len(rows),
          'unique_response_ids':len({x['ResponseId'] for x in rows}),
          'wept_valid':sum(isinstance(x['WEPTcc'],(int,float)) and 0<=x['WEPTcc']<=8 for x in rows),
          'share_binary_valid':sum(x['SHAREcc'] in (0,1) for x in rows),
          'share_unavailable':sum(x['SHAREcc'] not in (0,1) for x in rows),
          'conditions':dict(conditions)})
    names=set.intersection(*(set(v['conditions']) for v in records))
    matched={c:min(v['conditions'][c] for v in records) for c in sorted(names)}
    audit={'source_rows':sum(countries.values()),'country_codes':len(countries),
      'duplicate_nonmissing_response_id_extra_rows':sum(n-1 for k,n in ids.items() if k not in (None,'','NA')),
      'missing_response_ids':sum(v for k,v in ids.items() if k in (None,'','NA')),
      'source_sha256':hashlib.sha256(data).hexdigest(),'published_md5_verified':True,
      'license':'CC BY 4.0, Zenodo record 10345806; OSF project separately CC0',
      'countries':records,'condition_code_mapping':{k:sorted(v) for k,v in condition_map.items()},
      'potential_condition_matched_per_country':sum(matched.values()),
      'potential_condition_matched_without_SystemJust_per_country':sum(v for k,v in matched.items() if k!='SystemJust'),
      'sampling_performed':False,'training_started':False,
      'limitations':['Country is the original study sample code, not proof of national market representativeness or each person citizenship/residence.',
        'Translation/adaptation sheet flags South Korea SystemJust subtitles and China (TW)/English localization; provenance requires reconciliation.',
        'SHAREcc unavailable values cannot automatically be coded refusal; raw codebook includes non-users of social media.',
        'Zenodo snapshot has 59440 rows; later Scientific Data paper reports 59508, so versions must not be combined silently.',
        'These are public-interest persuasion experiments, not product advertisements or observed purchases.']}
    (ROOT/'자료품질검증.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),'utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['limitations','condition_code_mapping']},ensure_ascii=False))
if __name__=='__main__':main()
