import json,re,sys
fn=sys.argv[1] if len(sys.argv)>1 else 'raw/merged_nofigures.json'
D=json.load(open(fn,encoding='utf8'))
IND=re.compile(r'India|Bengal|Madras|Bombay|Hastings|Clive|Wellesley|Mornington|Cornwallis|Mysore|Tipp?[o0]|Hyder|Mahratta|Maratha|Poona|Peshwa|Calcutta|Ceylon|Nepal|Burm|Macartney|Afghan|Kabul|Lucknow|Oude|Awadh|Hyderabad|Nizam|Carnatic|Arcot|Surat|Fort St|Fort William|Bencoolen|Sumatra|Bushire|Persia|Goa|Anderson, D|D\. Anderson|Baghdad|Sind|Bussora|Basra|Ormuz|Gombroon|East India|E\. ?India|Pondicherry|Chandernagor|Sikh|Punjab|Lahore|Kashmir|Tibet|Bhutan|Assam|Orissa|Cuttack|Berar|Nagpur|Gwalior|Sindhia|Holkar|Mughal|Moghul|Great Mogul|Aurangz|Shah Jahan|Jahangir|Malabar|Travancore|Cochin|Tellicherry|Elphinstone|Raffles|Dalhousie|Canning|Dufferin|Curzon|Lytton|Mutiny|Kirkpatrick|Auckland|Ellenborough|Hardinge|Younghusband|Lhasa',re.I)
CIPH=re.compile(r'cypher|cipher|decypher|decipher|secret char|secret writ|in code|code lang|code word|cryptogra|figures',re.I)
ADMIN=re.compile(r'custody|distribution list|safe custody|certificates? of|staff|clerk|officer|duties|annual report|reduction in the use|safeguarding|arrangements|acknowledg|instructions (for|and)|supply of cipher|machine|stencil|publications \(|holders of|use of cipher code|codes?:|code book|cypher codes?|telegraphic address|destruction|possession and custody|transfer of|provision of|cipher officer',re.I)
out=[]
for r in D:
    t=(r.get('title_tsi','')+' '+r.get('scope_and_content_tsi',''))
    if not CIPH.search(t): continue
    ca=r.get('collection_area_tsi','')
    ind=bool(IND.search(t+' '+r['reference_ssi'])) or ca.startswith(('India','Orient','Endang'))
    cat='?'
    if re.search(r'decipher(ed)|deciphered|translat\w+ (in|is|filed)|decoded|key (to|of)|explanation of|decypher',t,re.I): cat='read/key?'
    if ADMIN.search(t) and not re.search(r'letter|despatch|dispatch',t,re.I): cat='admin'
    out.append((cat,ind,ca,r['reference_ssi'],t[:300].replace('\n',' '),r.get('date_range_tsi',''),r.get('viewer',''),r['id']))
json.dump(out,open('raw/classified.json','w',encoding='utf8'),ensure_ascii=False)
import collections;print(collections.Counter((o[0],o[1]) for o in out))
