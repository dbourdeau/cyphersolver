D="Ahau Imix Ik Akbal Kan Chicchan Cimi Manik Lamat Muluc Oc Chuen Eb Ben Ix Men Cib Caban Etznab Cauac".split()
M="Pop Uo Zip Zotz Tzec Xul Yaxkin Mol Chen Yax Zac Ceh Mac Kankin Muan Pax Kayab Cumku Uayeb".split()
def cr(n): h=(n+348)%365; return ((n+3)%13+1,D[n%20],h%20,M[h//20])
def lc(n): return '.'.join(str(x) for x in (n//144000,n//7200%20,n//360%20,n//20%18,n%20))
def num(s):
    a=list(map(int,s.split('.'))); return a[0]*144000+a[1]*7200+a[2]*360+a[3]*20+a[4]
for s in ("9.13.14.0.1","9.16.4.1.0","9.13.18.17.9","9.13.3.5.7"): print(s,cr(num(s)))
lo,hi=num("9.0.0.0.0"),num("9.19.0.0.0")
for h in (3,4,8,9): print('5 <day>',h,'Kayab:',[(lc(n),cr(n)[1]) for n in range(lo,hi) if cr(n)[0]==5 and cr(n)[2:]==(h,'Kayab')])
