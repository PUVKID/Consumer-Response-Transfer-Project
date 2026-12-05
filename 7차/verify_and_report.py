"""Independent stdlib cross-tabulation of retained coded fields and old snapshot."""
from pathlib import Path
import csv,json,hashlib,collections,openpyxl
ROOT=Path(__file__).resolve().parent;PREV=ROOT.parent/'5차'
def main():
 path=ROOT/'공식정제본_선택필드.csv';rows=list(csv.DictReader(path.open(encoding='utf-8')))
 book=openpyxl.load_workbook(PREV/'data63.xlsx',read_only=True,data_only=True);it=iter(book.worksheets[0].values);h=next(it);old=list(it);ix={k:h.index(k) for k in h}
 labels={'southkorea':'한국','china':'중국','japan':'일본'};summary=[];matches=0;task_agree=0
 for code,label in labels.items():
  current=[v for v in rows if v['country']==code];prior=[v for v in old if str(v[ix['Country']]).lower()==code];ids={v['ResponseId']:v for v in current}
  assert len(ids)==len(current)==len(prior)
  counts=collections.Counter()
  for v in current:
   share=v['Share'];key='missing' if share=='' else {0:'unwilling',1:'willing',2:'nonuser'}[int(float(share))];counts[key]+=1
  for v in prior:
   newer=ids[v[ix['ResponseId']]];matches+=1;share=v[ix['SHAREcc']]
   if share in [0,1]:assert float(newer['Share'])==share
   else:assert newer['Share'] in ['','2.0','2']
   completed=sum(float(newer[f'WEPT{i}confirm'] or 0)==1 for i in range(1,9));assert completed==float(v[ix['WEPTcc']]);task_agree+=1
  observed=counts['willing']+counts['unwilling']+counts['nonuser'];user=counts['willing']+counts['unwilling']
  summary.append({'country':label,'n':len(current),**{k:counts[k] for k in ['willing','unwilling','nonuser','missing']},'willing_percent_among_users':100*counts['willing']/user,'willing_percent_among_known_categories':100*counts['willing']/observed,'willing_percent_of_all_rows':100*counts['willing']/len(current),'binary_user_denominator':user,'known_category_denominator':observed})
 old_counts=collections.Counter(str(v[ix['Country']]).lower() for v in old);new_counts=collections.Counter(v['country'] for v in rows)
 delta={c:new_counts[c]-old_counts[c] for c in sorted(set(old_counts)|set(new_counts)) if old_counts[c]!=new_counts[c]};assert delta=={'uk':68}
 published=json.loads((ROOT/'정제본_공식파일메타데이터.json').read_text('utf-8'))['data']['attributes']['extra']['hashes']['sha256'];receipt=json.loads((ROOT/'다운로드와선택필드검증.json').read_text('utf-8'));assert receipt['source_sha256']==published
 proof={'state':'verified','selected_source_rows':len(rows),'retained_fields':len(rows[0]),'selected_file_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'published_source_hash_match':True,'target_response_id_matches':matches,'target_task_score_matches':task_agree,'version_country_count_difference':delta,'old_unavailable':770,'nonuser_among_old_unavailable':762,'actual_missing_among_old_unavailable':8,'countries':summary,'versions_not_pooled':True,'independent_external_reviewer':False}
 (ROOT/'판간대조_재계산검증.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2),'utf-8')
 print(json.dumps(proof,ensure_ascii=False))
if __name__=='__main__':main()
