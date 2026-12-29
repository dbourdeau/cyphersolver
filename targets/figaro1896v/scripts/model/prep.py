import json,re
A=json.load(open('../fig/ads.json',encoding='utf-8'));o=[]
for d,x in A:
    x=re.sub('[\x80-\x9f]','',x);x=re.sub(r'\?([^? ]{1,20})\?',r'\1',x);x=re.sub(r'\((dm|DNL|mb)[^)]*\).*$','',x)
    x=re.sub(r'(\w)- (\w)',r'\1\2',x)
    m=re.match(r'^(.{1,25}?)\s+[-–]\s+(.*)$',x);a,b=(m[1],m[2]) if m else ('',x)
    b=re.sub(r"[^\w' .,!-]",' ',b.lower().replace('’',"'"));b=re.sub(r'\s+',' ',b).strip()
    if len(b.split())>=4:o.append((d,a,b))
json.dump(o,open('ads2.json','w',encoding='utf-8'),ensure_ascii=False);print(len(o),sum(len(b.split()) for *_,b in o))
