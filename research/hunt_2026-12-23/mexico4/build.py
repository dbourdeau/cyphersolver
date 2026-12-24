# NOTE: ready.json and attach.json were corrected by the second reader (verified.json). Do not run this script again without carrying the corrections over.
# builds ready/held/attach/messages.json for lane mexico4 from the lists below
import json,os
H=os.path.dirname(os.path.abspath(__file__))
S='https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_'
A='AHSEDENA, Operaciones Militares, exp. XI/481.'
def sh(f,pp):
    s,n=f.split('_',1); n=n.replace('_',' vol. '); return f"{A}{s}/{n}, PDF p. {pp}"
def ln(f,pp):
    import re; return f"{S}{f}.pdf#page={re.match(r'[0-9]+',pp).group()}"
held=[];att=[];msg=[]
def h(kind,f,pp,title,reason):
    held.append(dict(title=title,shelfmark=sh(f,pp),link=ln(f,pp),reason=reason,kind=kind))
    msg.append(dict(system=title,status=kind,messages=[dict(shelfmark=sh(f,pp),link=ln(f,pp))],grouping='One key per item unless the reason says otherwise.'))
def a(id,f,pp,title,ev):
    att.append(dict(id=id,title=title,shelfmark=sh(f,pp),link=ln(f,pp),evidence=ev))
V='https://visor.cehm.org.mx/assets/docx/fondos/jzd/'
def cl(c): return V+c.replace('.','/')+f'/{c}.0001.jpg'
def cc(kind,cs,title,reason,grouping='Same correspondents, dates and system.'):
    cs=cs if isinstance(cs,list) else [cs]
    sm='CEHM-Carso, '+(cs[0] if len(cs)==1 else cs[0]+' and '+str(len(cs)-1)+' more (see messages.json)')
    held.append(dict(title=title,shelfmark=sm,link=cl(cs[0]),reason=reason,kind=kind))
    msg.append(dict(system=title,status=kind,messages=[dict(shelfmark='CEHM-Carso, '+x,link=cl(x)) for x in cs],grouping=grouping))
def ca(id,cs,title,ev):
    att.append(dict(id=id,title=title,shelfmark='CEHM-Carso, '+cs[0]+(f' and {len(cs)-1} more' if len(cs)>1 else ''),link=cl(cs[0]),messages=[dict(shelfmark='CEHM-Carso, '+x,link=cl(x)) for x in cs],evidence=ev))
exec(open(os.path.join(H,'items.py'),encoding='utf8').read())
for n,d in [('held',held),('attach',att),('ready',ready),('messages',msg)]:
    json.dump(d,open(os.path.join(H,n+'.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1); print(n,len(d))
