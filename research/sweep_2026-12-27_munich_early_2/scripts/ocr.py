import sys,re,html,subprocess,os,time
sys.stdout.reconfigure(encoding='utf-8'); v=int(sys.argv[1])
for p in sys.argv[2:]:
    f=f'ocr/{v}_{p}.html'
    if not os.path.exists(f): time.sleep(2); subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',f,f'https://api.digitale-sammlungen.de/ocr/bsb{v:08d}/{p}'])
    print(f'--- {v} p.{p}\n',re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',open(f,encoding='utf8').read()))))
