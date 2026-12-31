"""The frozen scripts read the key files from depot/. Run this once from the target folder: it copies them there from the repository and checks their SHA-256."""
import pathlib,shutil,hashlib,subprocess
H=pathlib.Path(__file__).resolve().parent.parent; T=H.parent.parent; d=H/'depot'; d.mkdir(exist_ok=True)
F={'key.tsv':('sfondrati1583/key.tsv','cff2ab99'),'key_addendum_2026-12-01.tsv':('sfondrati1583/key_addendum_2026-12-01.tsv','c0e78d4b'),
   'decrypt.py':('sfondrati1583/decrypt.py','e0bc6f85'),'key_donjuan.json':('genova1580/idiaquez1577/donjuan/key_frozen.json','529dd45a'),
   'quijote.txt':('esp318/lit/quijote.txt','27f5064a'),'core_sfondrato.py':('sfondrato1582/scripts/core.py','bc7346ef')}
for n,(p,h) in F.items():
    q=T/p; b=q.read_bytes() if q.exists() else subprocess.check_output(['git','-C',str(H),'show','HEAD:targets/'+p])
    s=hashlib.sha256(b).hexdigest(); print('ok ' if s.startswith(h) else 'DIFFERS',n)
    if not (d/n).exists(): (d/n).write_bytes(b)
