import sys,re
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))
from lit import T as A; from lit2 import T2
A=dict(A); A.update(T2); a={n:t for (n,L),t in A.items()}
def c(t): return re.sub(r'\s','',t)
X={}   # (name,variant)->(text,L)
p1="sivod tbamg nldsr uksnu seisa oreie oeryo eiyno enpso auiia atkkm ..... ksmoo irbea kttaa kyyer tmiru oseat alino keooo ..... ..... rivie cotbb bnojn tnomv lhian mzivv kmvrl nadth vgdkk kriim kphhr mpggt iltsk zinlt zinlv ieaun mbunt aihng dyvtv vlvvi lktmm sabna seppi onais myvis zdrin sskem lauyk ipsvs oerau etrii aibag nzuna zydie vteet dosun rvast yhmer hahpn abvvy rkioe trebg rtnel riovn iznna prnep lesdd vksgp uittv dnisi poika ovkai saemp egssi jtmly zasea aiyaa ipidt odept eymtb kmmri vsvmf ..... buica vinre iodhe bokkk pplke orooe"
n=len(c(p1)); X['146a','asis']=(c(p1),n); X['146a','front']=('.'*(675-n)+c(p1),675); X['146a','back']=(c(p1)+'.'*(675-n),675)
i=c(p1).index('ipidt'); X['146a','sheet']=(c(p1)[:i]+'.'*(675-n)+c(p1)[i:],675)
p2="nrknv ppprz odard ojsoa vraid vtedo nitet toaon tairu egzst hilcu lotin nokba tooln ebapd eobea ttois vauen ivatt siinn vospa ainhe vnyob aeais gkyna oaatd mviav vkgso p..ii .tiim iiffs aiepa joynm .edsa .iard kkbed htako evkdt sepo. lahtv dildn tondo ehvpo lajoh kaimv loskt eevte oouao assav oihkd vvzos bshoe onoat rsuyo paatn tettv ihvoo ooaon aaora aaevn ivsov oaino rupta ohsrv pvioz pitbo mhteb ohpiv ktu.. jtsns tmivz oantg ntlth iatan panyy ooaod adean lkzlo tzpao omoiv sesjv omait anano leppu kssot notoi saeks lsset ipsro eeael taupz sibgk psogh pnalo ridom ..... keuvz ebuku hihim lleao ..... mylla provi irehn inste reaks kosky rbtkk aueop zkdns yaolp pyvko zoast msena emnae nitzv yttam gkurk ptpes oyana rdrok oigry kitsa pipul nyrhe vmlip eteam skvop oagsa zynoo orouv tin.r ienvs uvvoa ezkks iiani asaon tiitn lniog oinos vtsui lstoi koste mtaso ahsio tiema ieznt ruvap gslao aoarp ooltl er"
n=len(c(p2)); print('146b',n); X['146b','767']=(c(p2),767); X['146b','asis']=(c(p2),n)
t=a['1196'].replace('xeoai rovnx','xeoai tmrer asxik coeos popne hmnxd daxem rovnx'); n=len(c(t)); print('1196',n); X['1196','525']=(c(t),525)
X['374','823']=(c(a['374']),823); print('374',len(c(a['374'])))
t=c(a['606']).lstrip('.')+'semnolseem'; print('606',len(t))
for L in(735,835,935,1035): X['606',str(L)]=('.'*(L-len(t))+t,L)
t=c(a['540']).lstrip('.'); print('540',len(t)); X['540','710']=('.'*(710-len(t))+t,710)
t=c(a['369']).lstrip('.'); t=t.replace('guvpu','guvpu'); print('369',len(t)); X['369','950']=('.'*(950-len(t))+t,950)
t=c(a['1132']).lstrip('.'); print('1132',len(t))
for L in(856,756): X['1132',str(L)]=('.'*(L-len(t))+t,L)
t=c(a['746']); print('746',len(t)); k=t.index('agiel'); g=710-len(t)
X['746','mid']=(t[:k]+'.'*g+t[k:],710); X['746','front']=('.'*g+t,710); X['746','back']=(t+'.'*g,710); X['746','asis']=(t,len(t))
t=c(a['190']); print('190',len(t))
for L in(845,945,1045): X['190',str(L)]=(t,L)
t=c(a['43']); print('43',len(t)); X['43','368']=(t,368)
t=c(a['543']); print('543',len(t)); X['543','945']=(t,945)
t=c(a['1090']).replace('ud...','paslv',1) if 0 else c(a['1090']); print('1090',len(t))
for L in(810,891,910,len(t)): X['1090',str(L)]=(t,L)
# controls
X['ctl95949','949']=(c(a['95949']),949); X['ctl162','810']=(c(a['162']),810)
X['47999','999']=(c(a['47999']),999)
if '113' in a: pass
t=c(a['p31']).lstrip('.'); print('p31',len(t)); 
for L in(645,845,945): X['p31',str(L)]=('.'*max(0,L-len(t))+t,L)
