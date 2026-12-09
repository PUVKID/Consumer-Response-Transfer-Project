"""Separate source-membership checks and conservative training gate; no model training."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import csv,json,re,hashlib,datetime,collections
ROOT=Path(__file__).resolve().parent;EXP=ROOT/'확장수집'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
class Anchors(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.href=None;self.parts=[]
    def handle_starttag(self,tag,attrs):
        if tag=='a':self.href=dict(attrs).get('href');self.parts=[]
    def handle_data(self,data):
        if self.href is not None:self.parts.append(data)
    def handle_endtag(self,tag):
        if tag=='a'and self.href is not None:
            self.links.append((self.href,' '.join(''.join(self.parts).split())));self.href=None
receipt=load(EXP/'일본_목록수집_영수증.json');source={}
for r in receipt['requests']:
    p=EXP/r['saved'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    a=Anchors();a.feed(p.read_text(encoding='utf-8'))
    for link,title in a.links:
        if '/notice/entry/'in link and title:source[urljoin(r['url'],link)]=title
with(EXP/'일본_공식공지_목록메타데이터.csv').open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
assert len(rows)==len({x['notice_url']for x in rows})==receipt['unique_notice_urls']
assert {x['notice_url']:x['title']for x in rows}==source
counts=dict(collections.Counter(x['document_kind']for x in rows));assert counts==receipt['by_kind']
robots=load(EXP/'robots_점검.json');assert robots[0]['permission'][0]['can_fetch']is False
assert robots[1]['permission'][0]['can_fetch']is True and robots[2]['status']==403
refs=load(ROOT/'세나라_확인문서_메타데이터.json')
for row in refs:assert hashlib.sha256((ROOT/row['document_file']).read_bytes()).hexdigest()==row['sha256']
report=dict(checked_at=datetime.datetime.now().astimezone().isoformat(),japanese_metadata_rows_source_checked=len(rows),unique_notice_urls=len(source),by_kind=counts,multiple_firm_title_notices=sum(bool(re.search(r'[0-9０-９]+社',x['title']))for x in rows),new_pdf_bodies=0,reference_pdfs_by_country=dict(collections.Counter(x['country']for x in refs)),raw_reference_pdfs=3,confirmed_training_examples=0,new_model_fits=0,independent_case_or_ad_count_confirmed=False,domestic_market_scope_verified=False,external_researcher_or_legal_review=False)
(ROOT/'확장수집_별도대조.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
gate=dict(checked_at=report['checked_at'],supersedes_prior_access_success_for_training_eligibility=True,training_allowed=False,domestic_market_scope_verified=False,reason='한국 결정문 사이트 자동수집 금지·중국 해당 서버 접근제약·광고 대상시장 근거·원문 권리·공통 라벨 미확정. 접근 성공과 AI 학습 적격성을 분리한다.',routes=[dict(country='한국',reference_pdfs=1,metadata_rows=10,collection='추가 자동수집 중지',basis='robots.txt: User-agent * / Disallow /; API sample user verification failed',source_url='https://case.ftc.go.kr/robots.txt',license='목록행 KOGL1·AI 표기와 공공데이터포털 제한없음 확인; 자동수집 허용으로 확대해석하지 않음',training_examples=0),dict(country='중국',reference_pdfs=1,metadata_rows=1,collection='해당 서버 추가 수집 보류',basis='robots.txt HTTP403; 크롤링 가능 여부 확인 불가. 접근 제한 우회 안 함.',source_url='https://fw.scjgj.sh.gov.cn/robots.txt',license='공식 행정결정 텍스트의 법정 제외 근거 확인; 제3자 광고 이미지·개인정보 포함 문서 전체의 포괄적 이용 허가 아님',training_examples=0),dict(country='일본',reference_pdfs=1,metadata_rows=len(rows),collection='공식 목록 수집 가능',basis='CAA robots checked allow; fiscal2024/2025 notice URLs separately verified',source_url='https://www.caa.go.jp/terms_of_use/',license='CAA PDL1.0; 출처·가공 표시, 제3자 콘텐츠·로고·이미지 제외. 공지 URL 수는 사건·광고 수 아님',training_examples=0)],next_action='독립된 공식 공개 배포·광고 대상시장 증거·공통 구성개념·사건/광고주 중복·라벨 검증을 확보한 후에만 학습. 공공데이터포털 목록 자체를 PDF 묶음 확보로 세지 않음.')
(ROOT/'학습적격성_현재판정.json').write_text(json.dumps(gate,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
