"""Fetch PAD images of given carte: fetch_carte.py <ua> <filza> <width> <carta[R|V]>...  e.g. 1009 415 700 128R 128V
Writes img/<filza>_<carta>_<side>_<width>.jpg. Unit pages list about 2000 carte; beyond that, ids are extrapolated."""
import re, sys, time, urllib.request
B = 'https://archiviodistatofirenze.cultura.gov.it'
ua, filza, width = sys.argv[1], sys.argv[2], sys.argv[3]
h = urllib.request.urlopen(f'{B}/archividigitali/unita-archivistica/?id={ua}', timeout=120).read().decode('utf-8', 'replace')
ids = {}
for i, lab in re.findall(r'riproduzione/\?id=(\d+)&(?:amp;)?ua=' + ua + r'">\s*([^<]*)', h):
    m = re.match(r'c\.\s*(\d+\w?)\s*([RV])', lab.strip())
    if m:
        ids[m.group(1) + m.group(2)] = int(i)
for want in sys.argv[4:]:
    rid = ids.get(want)
    if rid is None:
        print(want, 'not listed'); continue
    r = urllib.request.urlopen(f'{B}/archividigitali/riproduzione/?id={rid}&ua={ua}', timeout=120).read().decode('utf-8', 'replace')
    m = re.search(r'([0-9]+_C_[0-9A-Za-z]+_[RV])\.ptif', r)
    if not m:
        print(want, 'no ptif'); continue
    url = f'{B}/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/{filza}/{m.group(1)}.ptif/full/{width},/0/default.jpg'
    data = urllib.request.urlopen(url, timeout=180).read()
    fn = f'img/{filza.replace(" ", "")}_{want}_{width}.jpg'
    open(fn, 'wb').write(data)
    print(want, rid, m.group(1), len(data), fn, flush=True)
    time.sleep(1)
