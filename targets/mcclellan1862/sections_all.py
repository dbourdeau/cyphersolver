"""sections_all.py: for one telegram, the decoded sections as the package gives them (label, words in route order, decoder command).
Used by build_package.py, drafts and check_readings.py. Run in this folder (tx/ names) or with BASE pointing at the target."""
import subprocess,io,contextlib,re
from dec import run
SPECIAL={'011-0918':'special','012-0259':'special','011-0721':'halfcol','012-0365':'mcc0365','012-1201':'route5'}
def _rows_text(out):
    rows=[l for l in out.splitlines() if re.match(r'\s*\d+ ',l)]
    return ' '.join(l.split(None,1)[1] for l in rows)
def WHY(msg):
    if msg.startswith('NO LINE NUMBER'): return 'the first word gives no number of lines (words whose order is not settled)'
    if msg.startswith('NO ROUTE'): return 'the words do not fill a grid of the standard table (section incomplete)'
    return 'the words do not fit the grid'
def sections(sid,path):
    """path = transcription file. returns list of dicts: label, text (or None), cmd"""
    kind=SPECIAL.get(sid)
    if kind=='special':
        o=subprocess.run(['python3','special.py',sid,path],capture_output=True,text=True,check=True).stdout
        t=_rows_text(o); extra=[l for l in o.splitlines() if not re.match(r'\s*\d+ ',l)]
        return [dict(label={'011-0918':'one grid of 33 lines and 6 columns, route U6 D1 U5 D2 U4 D3','012-0259':'Burmah, 7 lines, column 4 sent one row low'}[sid],text=t,cmd=f'python3 special.py {sid} transcription/{sid}.txt',info=' / '.join(extra))]
    if kind=='halfcol':
        o=subprocess.run(['python3','halfcol.py',path,'12','U6,D1,U5,D2,U4,D3'],capture_output=True,text=True,check=True).stdout.strip().split('\n')
        return [dict(label='Director, 12 lines, half-column route U6 D1 U5 D2 U4 D3',text=o[-1],cmd=f'python3 halfcol.py transcription/{sid}.txt 12 U6,D1,U5,D2,U4,D3',info=o[0])]
    if kind=='mcc0365':
        o=subprocess.run(['python3','mcc0365.py',path],capture_output=True,text=True,check=True).stdout.strip().split('\n')
        return [dict(label='no indicator, 36 lines, route f1 U1 D4 U2 D5 U3 D6',text=' '.join(o[-36:]).replace('day_break','day break'),cmd=f'python3 mcc0365.py transcription/{sid}.txt',info='')]
    if kind=='route5':
        o=subprocess.run(['python3','route5.py',path,'0','11','U5,D3,U4,D2,U1'],capture_output=True,text=True,check=True).stdout.strip().split('\n')
        return [dict(label='Africa, forced to 11 lines, route U5 D3 U4 D2 U1',text=' '.join(o[:11]),cmd=f'python3 route5.py transcription/{sid}.txt 0 11 U5,D3,U4,D2,U1',info=o[-1])]
    with contextlib.redirect_stdout(io.StringIO()): out=run(path,quiet=True)
    res=[]
    for name,n,k,text,info in out:
        ok=isinstance(info,dict)
        lab=f'{name}' + (f', {n} lines, {k} columns' if ok else '')
        res.append(dict(label=lab,text=text if ok else None,cmd=f'python3 dec.py transcription/{sid}.txt',
                        info=(('blinds: '+' '.join(info['blinds'])) if ok else f'{len(info)} words; '+WHY(text)),words=None if ok else info))
    return res
