"""Read official CC0 cleaned data; retain only specified coded fields, no free text."""
from pathlib import Path
import sys,json,urllib.request,hashlib,io,time
# Install dependencies from the public requirements or R package notes.
import pandas as pd
import numpy as np
import openpyxl
ROOT=Path(__file__).resolve().parent;PREV=ROOT.parent/'5차'
def save(n,x):(ROOT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),'utf-8')
def main():
 meta=json.loads((ROOT/'정제본_공식파일메타데이터.json').read_text('utf-8'))['data']
 license=json.loads((PREV/'OSF_利用条件.json').read_text('utf-8'))['data']['attributes'];assert license['name']=='CC0 1.0 Universal'
 url=meta['links']['move']+'?action=download';data=bytearray();started=time.time()
 with urllib.request.urlopen(url,timeout=60) as response:
  while True:
   chunk=response.read(4*1024*1024)
   if not chunk:break
   data.extend(chunk);print(f'downloaded {len(data)}/{meta["attributes"]["size"]} bytes',flush=True)
 assert len(data)==meta['attributes']['size']
 checksum=hashlib.sha256(data).hexdigest();assert checksum==meta['attributes']['extra']['hashes']['sha256']
 cols=['ResponseId','country','teams','cond','condName','UserLanguage','Share','Finished','Gender','Age','Education.2']+[f'WEPT{i}confirm' for i in range(1,9)]
 # The official CSV contains legacy single-byte encoded free text. Retained coded
 # string fields are required to be ASCII, so no semantic encoding guess is used.
 frame=pd.read_csv(io.BytesIO(data),usecols=cols,low_memory=False,encoding='latin-1')
 for column in ['ResponseId','country','teams','condName','UserLanguage']:
  assert frame[column].dropna().map(lambda value:str(value).isascii()).all(),column
 save('다운로드와선택필드검증.json',{'source_file':'data_notimers.csv','source_url':url,'source_bytes':len(data),'source_sha256':checksum,'published_hash_match':True,'project_license':license['name'],'rows':len(frame),'columns_retained':cols,'decoding':'latin-1 byte-preserving parse; all retained coded string fields independently ASCII-checked; free text not retained','first_attempt':'UTF-8 parse failed on source free-text bytes; fixed without replacement characters','free_text_contact_timestamps_not_retained':True,'raw_full_file_not_saved':True,'seconds':time.time()-started})
 del data
 frame.to_csv(ROOT/'공식정제본_선택필드.csv',index=False)
 book=openpyxl.load_workbook(PREV/'data63.xlsx',read_only=True,data_only=True);it=iter(book.worksheets[0].values);headers=next(it);old=pd.DataFrame(it,columns=headers)
 summaries=[]
 for code,label in [('southkorea','한국'),('china','중국'),('japan','일본')]:
  new=frame[frame.country==code].copy();prior=old[old.Country.str.lower()==code].copy()
  assert new.ResponseId.notna().all() and not new.ResponseId.duplicated().any()
  joined=prior.merge(new,on='ResponseId',how='outer',indicator=True,suffixes=('_old','_new'),validate='one_to_one')
  both=joined[joined['_merge']=='both'].copy();old_share=pd.to_numeric(both.SHAREcc,errors='coerce')
  confirm_cols=[f'WEPT{i}confirm' for i in range(1,9)]
  confirms=both[confirm_cols].apply(pd.to_numeric,errors='coerce')
  confirm_count=confirms.eq(1).sum(axis=1);old_task=pd.to_numeric(both.WEPTcc,errors='coerce')
  cross=pd.crosstab(old_share.fillna('unavailable'),both.Share.fillna('missing'),dropna=False)
  summary={'country':label,'old_rows':len(prior),'latest_rows':len(new),'matched_ids':len(both),'old_only_ids':int((joined['_merge']=='left_only').sum()),'latest_only_ids':int((joined['_merge']=='right_only').sum()),'teams':new.teams.value_counts().to_dict(),'language_codes':new.UserLanguage.value_counts(dropna=False).astype(int).to_dict(),'share_raw_counts':{str(k):int(v) for k,v in new.Share.value_counts(dropna=False).items()},'share_old_new_cross':{'old='+str(i)+',new='+str(j):int(cross.loc[i,j]) for i in cross.index for j in cross.columns if cross.loc[i,j]},'wept_count_agreement':int((confirm_count==old_task).sum()),'wept_count_disagreement':int((confirm_count!=old_task).sum()),'all_confirm_missing':int(confirms.isna().all(axis=1).sum()),'confirm_values':sorted({str(v) for col in confirm_cols for v in new[col].dropna().unique()})}
  summaries.append(summary);print(json.dumps(summary,ensure_ascii=False),flush=True)
 save('共有項目_版間照合.json',{'countries':summaries,'global_rows':len(frame),'global_country_counts':frame.country.value_counts().to_dict(),'no_versions_pooled':True,'field_coding_requires_codebook':True})
if __name__=='__main__':main()
