"""Checks the hashes of the second batch and writes its tables again in a temporary folder. python3 hand_images_2312/second_batch/rerun_2.py"""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
D=pathlib.Path(__file__).resolve().parent; P=D.parent
for fz in ('FREEZE3.sha256','FREEZE4.sha256'):
    for l in (D/fz).read_text().splitlines()[1:]:
        h,f=l.split(); p=D/f if (D/f).exists() else P/f
        print(fz,f,'ok' if hashlib.sha256(p.read_bytes()).hexdigest()==h else 'HASH DIFFERS')
with tempfile.TemporaryDirectory() as t:
    t=pathlib.Path(t)/'a'/'b'; t.mkdir(parents=True)
    for f in ('compare.py','read_2.py','transcription_2.txt'): shutil.copy(D/f,t)
    for f in ('reading_00134.tsv','reading_00157L.tsv'): shutil.copy(P/f,t.parent)
    shutil.copy(P.parent/'key_sperling1679_v4.tsv',t.parent.parent)
    for s in ('compare.py','read_2.py'): subprocess.run([sys.executable,'-B',str(t/s)],check=True)
    for f in ('compare_00134.tsv','compare_00157L.tsv','reading_00143L.tsv','reading_00135R.tsv'):
        print(f,'same' if (t/f).read_bytes()==(D/f).read_bytes() else 'DIFFERS')
