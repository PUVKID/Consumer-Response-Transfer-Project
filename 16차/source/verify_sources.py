import csv,datetime,hashlib,json,re,sys,unicodedata
from pathlib import Path
from lxml import html
import pymupdf
ROOT=Path(__file__).resolve().parent
def load(n):return json.loads((ROOT/n).read_text(encoding='utf-8-sig'))
def tree(n):return html.fromstring((ROOT/n).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def flat(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',s)).replace('–','-').replace('－','-')
def pdf(n):
    data=(ROOT/n).read_bytes();assert data.startswith(b'%PDF-')
    d=pymupdf.open(stream=data,filetype='pdf');text='\n'.join(p.get_text()for p in d)
    return d,text

# The API sample returned HTTP200 but rejected user verification. Do not count
# it as a downloaded case or try other users' credentials.
api=load('한국_API_접근응답.txt');assert '실패'in api['result']
krows=[]
for tr in tree('한국_광고검색_1쪽.html').xpath('//tr'):
    r={x.get('name'):x.get('value')for x in tr.xpath('.//input[@name]')}
    if'csno'not in r:continue
    assert '광고'in r['csname']
    links=tr.xpath('.//a[contains(@href,"kogl.or.kr")]/@href')
    assert 'https://www.kogl.or.kr/info/licenseType1.do'in links
    assert 'https://www.kogl.or.kr/info/licenseTypeAi.do'in links
    krows.append({'country':'한국','case_id':r['csno'],'decision_id':r['blno'],'decision_date':r['apdate'],'source':'https://case.ftc.go.kr/ocp/co/ltfr.do?caseNm=%EA%B4%91%EA%B3%A0&pageIndex=1','license':'KOGL 1 + AI links on this row','is_complete_case_text_downloaded':False})
assert len(krows)==10 and len({r['case_id']for r in krows})==10
kmeta=load('한국_공개다운로드_인자.json');kd,kt=pdf('한국_공개의결서_다운로드응답.bin')
assert flat(kmeta['decision_id']).replace('의결','')in flat(kt)
assert flat(kmeta['case_id'])in flat(kt)
assert flat(kmeta['date']).replace('-','')in re.sub(r'[^0-9]','',kt[:180])
krows[0]['is_complete_case_text_downloaded']=True
with (ROOT/'한국_광고_목록메타데이터.csv').open('w',encoding='utf-8-sig',newline='')as f:
    w=csv.DictWriter(f,fieldnames=krows[0]);w.writeheader();w.writerows(krows)

cnurl='https://fw.scjgj.sh.gov.cn/shaic/punish%21detail.action?uuid=2c984a3097f9254501980483cc36063f'
ct=' '.join(tree('중국_공식문서_목록행.html').itertext())
cd,cbody=pdf('중국_공식결정문.pdf')
assert '行政处罚决定书文号'in flat(ct)and '152025003003'in flat(ct)and'152025003003'in flat(cbody)
assert '虚假广告'in flat(ct)and '2025-07-03'in ct
jurl='https://www.caa.go.jp/notice/entry/043542/'
jt=' '.join(tree('일본_사례공지.html').itertext());jd,jbody=pdf('일본_공식처분_참조.pdf')
assert '2025年09月12日'in flat(jt)and '措置命令'in jt
assert '第5条第2号'in flat(jt)and'有利誤認'in jt
assert '措置命令'in flat(jbody) and '令和7年9月12日'in flat(jbody)
reference=[
 dict(krows[0],document_file='한국_공개의결서_다운로드응답.bin',pdf_pages=len(kd),sha256=sha(ROOT/'한국_공개의결서_다운로드응답.bin')),
 {'country':'중국','case_id':'沪市监浦处〔2025〕152025003003号','decision_id':'沪市监浦处〔2025〕152025003003号','decision_date':'2025-07-03','source':cnurl,'license':'Official administrative decision text: PRC Copyright Law Article5(1); third-party images/private identifiers excluded','is_complete_case_text_downloaded':True,'document_file':'중국_공식결정문.pdf','pdf_pages':len(cd),'sha256':sha(ROOT/'중국_공식결정문.pdf')},
 {'country':'일본','case_id':'CAA-entry-043542','decision_id':'notice-entry-043542','decision_date':'2025-09-12','source':jurl,'license':'CAA PDL1.0; third-party and excluded content not covered','is_complete_case_text_downloaded':True,'document_file':'일본_공식처분_참조.pdf','pdf_pages':len(jd),'sha256':sha(ROOT/'일본_공식처분_참조.pdf')}
]
(ROOT/'세나라_확인문서_메타데이터.json').write_text(json.dumps(reference,ensure_ascii=False,indent=2),encoding='utf-8')
receipt={'round':16,'checked_at':datetime.datetime.now().astimezone().isoformat(),'public_korean_metadata_rows':10,'korean_api_sample_case_records':0,'korean_ordinary_public_download_worked':True,'downloaded_reference_pdfs_by_country':{'한국':1,'중국':1,'일본':1},'pilot_reference_document_count':3,'is_balanced_training_corpus':False,'new_model_fits':0,'new_consumer_response_participants':0,'supervised_common_gold_labels_available':False,'third_party_images_excluded_from_training':True,'personal_identifiers_not_in_derived_metadata':True,'source_case_numbers_and_dates_checked':True,'external_researcher_or_legal_review':False,'case_status_after_original_notice_not_rechecked':True,'sha256':{n:sha(ROOT/n)for n in ['한국_광고검색_1쪽.html','한국_공개의결서_다운로드응답.bin','중국_공식문서_목록행.html','중국_공식결정문.pdf','일본_사례공지.html','일본_공식처분_참조.pdf','일본_공식집계.pdf','일본_이용조건.html','일본_PDL10.html','중국_저작권법_공식.html','한국_KOGL_AI.html','한국_KOGL_1유형.html']}}
(ROOT/'출처_접근_별도검증.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in receipt.items()if k!='sha256'},ensure_ascii=False))
