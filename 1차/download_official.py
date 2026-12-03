from pathlib import Path
import urllib.request, hashlib, json, sys
root=Path(__file__).resolve().parent
out=root/'공식원본';out.mkdir(exist_ok=True)
files={'README.md':'f90bde630b91e604fa7179917928b8c8','Dataset1.xlsx':'e877b822833df523f9e6105e51f5aa5e','Dataset2.xlsx':'661efc547efcfce413249f8282845398','Dataset3.xlsx':'0b6311e1ae991affcdf961b29c21dec3'}
receipts=[]
for name,md5 in files.items():
    url='https://zenodo.org/records/22938743/files/'+name+'?download=1'
    request=urllib.request.Request(url,headers={'User-Agent':'Academic feasibility research; Python urllib'})
    with urllib.request.urlopen(request,timeout=90) as r: content=r.read()
    if hashlib.md5(content).hexdigest()!=md5: raise ValueError('Official checksum mismatch: '+name)
    (out/name).write_bytes(content)
    receipts.append(dict(file=name,url=url,bytes=len(content),md5=md5,sha256=hashlib.sha256(content).hexdigest(),license='CC-BY-4.0',source_record='https://zenodo.org/records/22938743',version='v1'))
(root/'다운로드검증.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(receipts,ensure_ascii=False))
print((out/'README.md').read_text(encoding='utf-8'))
