import gzip, re, subprocess, sys, random
REPO, OUT = sys.argv[1], sys.argv[2]
def git(*a): return subprocess.run(["git","-C",REPO,*a],capture_output=True,check=True).stdout
names = [n for n in git("ls-tree","-r","--name-only","origin/main","targets").decode().splitlines()
         if re.search(r"(^|/)(ru|reading|reading-ru|plaintext_ru|reading_ru)\.(txt|md)$", n)
         and re.search(r"192[01]|191[89]|swet|salambo|kopp|krassin", n)
         and not re.search(r"raion1921|stomoniakov1921", n)]
def cyr(t):
    ls=[l for l in t.splitlines() if len(re.findall("[а-яё]",l.lower()))>0.5*max(1,len(re.findall(r"[^\W\d_]",l)))]
    return re.sub(r"[\[\]()«»„“*`>_|]","","\n".join(ls))
tel=[]
for n in names:
    c=cyr(git("show","origin/main:"+n).decode("utf8","replace"))
    if len(c)>40: tel.append(c)
wiki=gzip.decompress(git("show","origin/main:targets/stomoniakov1921/ru_wiki_corpus.txt.gz")).decode()
dig=["nolq","odin","dva","tri","chetyre","piatq","schestq","semq","vosemq","deviatq"]
base=dict(zip("абвгдезийклмнопрстуфыьъэё","abvgdeziiklmnoprstufyqqee"))
def tr(t,v,R):
    m=dict(base); m.update({"ж":"j","ю":"iu","я":"ia"})
    m.update({"х":["ch","kh","h"][v%3],"ц":["z","ts"][v%2],"ч":["tsch","ch","ch"][v%3],"ш":["sch","sh","sch"][v%3],"щ":["schtsch","sz","sch"][v%3]})
    o=[]
    for ch in t.lower():
        if ch in m: o.append(m[ch])
        elif ch.isdigit(): o.append(dig[int(ch)])
        elif ch==".": o.append("stop" if R.random()<.7 else "")
        elif ch==",": o.append(R.choice(["","","zpt","x"]))
        elif "a"<=ch<="z": o.append(ch)
    return "".join(o)
R=random.Random(1)
nums=("один два три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать восемнадцать девятнадцать двадцать тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто сто двести триста четыреста пятьсот шестьсот семьсот восемьсот девятьсот тысяча тысяч миллион миллионов первого второго третьего четвертого пятого шестого седьмого восьмого девятого десятого января февраля марта апреля мая июня июля номер номера ваше радио телеграмма получена марок фунтов пудов рублей долларов").split()
nt=" ".join(R.choice(nums) for _ in range(4000))
with open(OUT+"/corpus.txt","w") as f:
    for v in range(6):
        for c in tel:
            for _ in range(3): f.write(tr(c,v,R)+"\n")
        f.write(tr(nt,v,R)+"\n"); f.write(tr(wiki,v,R).replace("stop","")+"\n")
print(len(names),len(tel),sum(map(len,tel)),len(wiki))
