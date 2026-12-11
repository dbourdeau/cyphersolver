"""Build docs/coverage.html and coverage-data.json: sweep coverage by volume, from tools/build_coverage.py.

One coloured row per volume. The rows are drawn in the browser, one series at a time, from coverage-data.json.
Called from _build_site.py before the pages are processed, like archives.html, so it gets the nav and footer.
"""
import collections, html, json, pathlib, sys
HERE = pathlib.Path(__file__).parent
REPO = 'https://github.com/dbourdeau/cyphersolver'
ARCHIVES = {'bnf': ('Bibliothèque nationale de France', 'Paris'), 'riksarkivet': ('Riksarkivet', 'Stockholm')}
# status -> (mark, name, what it means)
STATUS = [('green', '✓', 'Cipher found', 'We or a contributor found cipher here. The label says if it has been read.'),
          ('orange', '?', 'Possible cipher', 'Reported in a description, or flagged by a search. Not confirmed.'),
          ('red', '○', 'Nothing found', 'The whole volume was searched. That search found nothing.'),
          ('grey', '–', 'Not fully searched', 'Only partly checked, or not checked at all.')]
LABELS = {'unread': 'some still unread', 'read': 'read', 'found': 'found', 'reported': 'reported', 'flagged': 'flagged', 'none found': 'nothing found', 'part': 'partly checked', 'none': 'not checked'}


_BUILT = []
REQ_NAME = {'bnf': 'Bibliothèque nationale de France', 'riksarkivet': 'Riksarkivet'}      # the same archive in archive_requests.json


def built_data():
    """The coverage rows, built once a run (archives.html uses them too)."""
    if not _BUILT:
        sys.path.insert(0, str(HERE.parent / 'tools'))
        import build_coverage as BC
        b = BC.build(); bad = BC.problems(b)
        if bad: raise SystemExit('coverage: ' + '; '.join(bad[:5]))
        _BUILT.append((BC, b))
    return _BUILT[0]


def home_count(rows, archive=None):
    """Volumes anyone can search from home: images online, not fully searched."""
    return sum(bool(r.get('worth') and r.get('online')) for r in rows if archive in (None, r['archive']))


def tabs(current):
    """The two ways to help, shown under the hero of coverage.html and archives.html."""
    import _archives_page as AR
    _, b = built_data()
    live = sum(r['status'] in AR.LIVE for r in AR.load())
    t = [('coverage', 'coverage.html', 'Search from home', f'{home_count(b["volumes"]):,} volumes are online and not fully searched'),
         ('archives', 'archives.html', 'Go in person, or order', f'{live:,} pieces only an archive or a library can supply')]
    return ('<nav class="atabs" aria-label="Two ways to help">'
            + ''.join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}><b>{a}</b><span>{d}</span></a>' for k, h, a, d in t) + '</nav>')


def build_html(pages):
    import _archives_page as AR
    BC, built = built_data()
    live = collections.Counter(r['archive'] for r in AR.load() if r['status'] in AR.LIVE)
    req = {a: [live[n], 'archives.html#q=' + n.replace(' ', '%20')] for a, n in REQ_NAME.items() if live[n]}
    d = built['volumes']
    arch = {a: list(v) for a, v in ARCHIVES.items()}
    for r in d:
        if r.get('institution'): arch.setdefault(r['archive'], [r['institution'], ''])
    folder = {f: p['slug'] for p in pages for f in p.get('folders') or []}
    out = []
    for r in d:
        o = {k: r[k] for k in ('id', 'archive', 'series', 'mark', 'status', 'label', 'older', 'title', 'date', 'link', 'images', 'seen', 'prog', 'cp', 'fl', 'worth', 'easy', 'view', 'online', 'offline') if r.get(k)}
        its = []
        for i in r.get('items', []):
            href = i.get('href', '')
            t = i['src'][7:] if i['src'].startswith('target ') else ''
            if t: href = f'{folder[t]}.html' if t in folder else f'{REPO}/tree/main/targets/{t}'
            its.append({'s': i['state'], 't': i['label'], 'h': href, 'v': int(i['seen'])})
        if its: o['items'] = its
        if r.get('checks'):
            o['checks'] = [{**{k: v for k, v in c.items() if k != 'source'}, 'h': (c['source'] if c['source'].startswith('http') else f'{REPO}/blob/main/{c["source"]}') if c.get('source') else ''} for c in r['checks']]
        out.append(o)
    (HERE / 'coverage-data.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8', newline='\n')
    n = collections.Counter(r['status'] for r in d)
    import build_sweeps as BS                       # tools/ is on the path since built_data()
    L = BS.build({r['archive'] for r in d})
    for a in L['archives']:
        k = next((c for c, rid in BS.COVERAGE_ARCHIVES.items() if rid == a['id']), None)
        if k:
            c = collections.Counter(r['status'] for r in d if r['archive'] == k)
            a['cov'] = k; a['vol'] = [c[x] for x, *_ in STATUS]
    (HERE / 'coverage-sweeps.json').write_text(json.dumps(L, ensure_ascii=False, separators=(',', ':')), encoding='utf-8', newline='\n')
    views = [('archives', 'Archives', len(L['archives'])), ('sweeps', 'Sweeps', len(L['sweeps'])), ('gaps', 'Open gaps', len(L['gaps'])), ('shelves', 'Shelves', len(d))]
    vsw = ''.join(f'<button type="button" class="vview" data-view="{k}" aria-pressed="{"true" if k == "archives" else "false"}">{lab} <b>{c:,}</b></button>' for k, lab, c in views)
    chips = ''.join(f'<button type="button" class="vchip s-{k}" data-s="{k}" aria-pressed="false" title="{html.escape(desc)}"><span class="vm" aria-hidden="true">{m}</span>{lab} <b>{n[k]:,}</b></button>'
                    for k, m, lab, desc in STATUS)
    legend = ''.join(f'<dt class="s-{k}"><span class="vm" aria-hidden="true">{m}</span> {lab}</dt><dd>{html.escape(desc)}</dd>' for k, m, lab, desc in STATUS)
    meta = json.dumps({'status': {k: [m, lab] for k, m, lab, _ in STATUS}, 'archives': arch, 'labels': LABELS, 'inv': built['inventory'], 'req': req, 'next': [r['id'] for r in BC.next_up(built, 20)], 'repo': REPO}, ensure_ascii=False)
    old = sum(bool(r.get('older')) for r in d)
    worth = home_count(d); easy = sum(bool(r.get('easy')) for r in d)
    E = html.escape
    items = []
    for r in BC.next_up(built, 20):
        sub = ' · '.join(x for x in (r.get('title'), r.get('date'), arch[r['archive']][0]) if x)
        items.append(f'<li><div class="vn1"><a href="{E(r.get("link", ""))}" rel="noopener">{E(r["mark"])}</a><span>{E(sub)}</span></div>'
                     f'<ul class="vwhy">{"".join(f"<li>{E(w[:1].upper() + w[1:])}</li>" for w in r["why"])}</ul></li>')
    nxt = f'<ol class="vnext">{"".join(items[:5])}</ol>'
    if items[5:]: nxt += f'<details class="vmore"><summary>Show {len(items) - 5} more</summary><ol class="vnext" start="6">{"".join(items[5:])}</ol></details>'
    t = built['rank_test']; pc = lambda a: f'{round(100 * a[0] / a[1])}%'
    test = (f'<p class="vnote">Does this ranking work? We tested it on the {t["n"]} volumes already searched, hiding each volume&rsquo;s own result. '
            f'Cipher was in {t["top"][0]} of the top {t["top"][1]} ({pc(t["top"])}), and in {t["rest"][0]} of the other {t["rest"][1]} ({pc(t["rest"])}). '
            'The rules were written after looking at these same volumes, so this is a rough guide and not a promise.</p>') if t else ''
    mrows = ''.join(f'<tr><th scope="row">{E(k)}</th><td>found cipher in {m["found"]} of {m["found"] + m["missed"]} volumes that have it</td>'
                    f'<td>{m["alarm"]} in {m["alarm"] + m["clean"]} volumes with none</td><td>Measured here: each volume was later searched in full</td></tr>'
                    for k, m in built['misses'].items())
    mrows += ('<tr><th scope="row">TAMIS v0.1</th><td>missed 3 of 7 known pieces (a few cipher words inside a normal page)</td><td>7 views flagged in about 3,600 (0.2%)</td>'
              f'<td>Reported by its author (<a href="{REPO}/pull/1173">pull request 1173</a>). Not measured here yet</td></tr>')
    bench = len(BC.benchmark(built))
    by = {a: collections.Counter(r['status'] for r in d if r['archive'] == a) for a in arch}
    table = ''.join(f'<tr><th scope="row">{html.escape(arch[a][0])}</th>' + ''.join(f'<td>{c[k]:,}</td>' for k, *_ in STATUS) + '</tr>' for a, c in by.items())
    heads = ''.join(f'<th scope="col">{lab}</th>' for _, _, lab, _ in STATUS)
    again = f'<button type="button" class="vchip vflag" id="vold" aria-pressed="false">Red volumes to search again ({old})</button>' if old else ''
    (HERE / 'coverage.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sweep coverage — which volumes hold cipher</title>
<meta name="description" content="A trial list of {len(d):,} archive volumes: where cipher was found, where a search found nothing, and what nobody has searched.">
<link rel="stylesheet" href="style.css">
</head>
<body id="top">
<!-- site:nav -->

<section class="hero">
  <h1>Sweep coverage</h1>
  <p class="sub">Where has the project looked for secret writing, and how closely? {len(L['archives'])} archives, {len(L['sweeps'])} sweeps, and {len(d):,} volumes followed one by one. Most volumes have not been fully searched, and anyone can search one from home.</p>
  <p class="vcta"><button type="button" class="vgo" id="vdice">Pick a volume for me</button> <a href="#next">or see the {len(items)} best to search next</a></p>
</section>
{tabs('coverage')}

<main class="wrap">
<div class="vtool" id="vtool">
<div class="vviews" role="group" aria-label="What to show">{vsw}</div>
<div class="vset" data-set="ledger"><div class="vbar"><input type="search" id="lq" placeholder="Search an archive, a city, a country or a sweep" aria-label="Search the archives and sweeps"><span class="vcount" id="lc" aria-live="polite"></span></div>
<div class="vchips" id="lchips" role="group" aria-label="Filters"></div></div>
<div class="vset" data-set="shelves" hidden><div class="vbar"><input type="search" id="vq" placeholder="Search a shelfmark, name or date" aria-label="Search the volumes">
<select id="va" aria-label="Archive"><option value="">All archives</option>{''.join(f'<option value="{k}">{html.escape(v[0])}</option>' for k, v in arch.items())}</select>
<span class="vcount" id="vc" aria-live="polite"></span><button type="button" class="vchip vflag" id="vr" hidden>Clear filters</button></div>
<div class="vchips" role="group" aria-label="Filters">{chips}<span class="vsep" aria-hidden="true"></span><button type="button" class="vchip vflag" id="vworth" aria-pressed="false">Still worth searching ({worth:,})</button><button type="button" class="vchip vflag" id="veasy" aria-pressed="false" title="Unread cipher beside solved cipher">Easy start ({easy})</button>{again}</div>
</div>
</div>
<p class="vnote" data-note="archives">Depth is the closest search on record for an archive. <b>A catalogue search cannot show that an archive holds no cipher:</b> catalogues rarely note it.</p>
<p class="vnote" data-note="sweeps" hidden>Every sweep in the research notes, newest first within its area. &ldquo;Finds&rdquo; are the leads a sweep kept: 0 means it searched and kept nothing, a dash means it kept its finds elsewhere.</p>
<p class="vnote" data-note="gaps" hidden>From the project&rsquo;s coverage notes, as each sweep recorded it. No archive was contacted to write them, so a block may have lifted since.</p>
<p class="vnote" data-note="shelves" hidden>Spines stand in shelf order. Pick a series name to list its volumes. <b>Red does not mean &ldquo;no cipher&rdquo;:</b> one search, with one method, found nothing.</p>
<div class="vx2">
<div id="led"><p>Loading the archives&hellip;</p></div>
<div id="vols" hidden></div>
<aside class="vpane" id="vpane" aria-label="What you picked"></aside>
</div>
<div class="vtip" id="vtip" hidden></div>
<noscript><p>This list needs JavaScript. The search records are in <a href="{REPO}/blob/main/sweep_coverage.json">sweep_coverage.json</a>.</p></noscript>
<details class="vkey"><summary>What the colors and the bars mean</summary>
<dl>{legend}</dl>
<p>A few cipher words inside a normal letter are easy to miss, so a red volume can still hold cipher. A catalogue search never makes a volume red.</p>
<p>The bar on a volume is the whole volume, first image on the left.</p>
<ul><li><span class="k k-seen"></span> Share of the images a person or an AI model looked at</li><li><span class="k k-prog"></span> Share a program scored</li><li><span class="k k-cp"></span> Cipher</li><li><span class="k k-fl"></span> Flagged, not checked</li></ul>
<p>Click a mark on the bar to open that image at the archive. A sample is spread through the volume; the bar shows only how much was seen. &ldquo;Why this color&rdquo; gives the method, the date and the tool version of each search.</p></details>
<details class="vtable"><summary>Count by archive</summary><div class="tw"><table><thead><tr><th scope="col">Archive</th>{heads}</tr></thead><tbody>{table}</tbody></table></div></details>

<h2 id="next">Best volumes to search next</h2>
<p class="vlede">These {len(items)} volumes are online, are not fully searched, and look most like the volumes where cipher was already found. Anyone can take one, at any time. There is nothing to reserve.</p>
{nxt}
{test}

<h2 id="methods">How much does each search method miss?</h2>
<div class="tw"><table><thead><tr><th scope="col">Method</th><th scope="col">Cipher found</th><th scope="col">False alarms</th><th scope="col">How we know</th></tr></thead><tbody>{mrows}</tbody></table></div>
<p>These numbers are small, so read them as a first measure. To test a method fairly, run it on the {bench} volumes where the cipher images are already known and compare. <a href="{REPO}/blob/main/research/COVERAGE_SWEEP.md">How to do that, and how to add your own search</a>.</p>

<h2 id="about">About this list</h2>
<p>The archives, sweeps and open gaps are drawn from the project&rsquo;s research notes: one folder per sweep, its list of finds, and <a href="{REPO}/blob/main/research/COVERAGE.md">the coverage notes</a>. Each find is matched to its holding archive by its shelfmark, so a find with an unusual shelfmark may be missing from its archive&rsquo;s count.</p>
<p>The shelves are a trial. For Riksarkivet, 18 series (the Diplomatica series and Skrivelser till konungen) are counted against the archive&rsquo;s own list of volumes: each of those series shows how many volumes the archive holds and how many have images online. Everything else, and all of the BnF, lists only volumes the project has listed, searched or worked on. It comes from the <a href="catalogue.html">catalogue</a>, the write-ups, the project&rsquo;s search notes and <a href="{REPO}/blob/main/sweep_coverage.json">the search records</a>. Some volumes are left out on purpose.</p>
<p>A volume keeps every search made of it. A new search is added beside the old ones. When a find is not in the catalogue yet, the list says only that cipher was found. Found a mistake? <a href="contribute.html">Tell us</a>.</p>
</main>
<!-- site:footer -->
<script id="vmeta" type="application/json">{meta}</script>
<script>
{JS}
</script>
</body>
</html>
''', encoding='utf-8')
    return len(d)


JS = r'''
(function(){
var M=JSON.parse(document.getElementById('vmeta').textContent),S=M.status,ORD=Object.keys(S),D=[],byId={};
function $(i){return document.getElementById(i);}
var box=$('vols'),q=$('vq'),sel=$('va'),rst=$('vr'),cnt=$('vc'),pane=$('vpane'),tip=$('vtip'),tool=$('vtool'),vworth=$('vworth'),veasy=$('veasy'),vold=$('vold'),
 chips=[].slice.call(document.querySelectorAll('.vchip[data-s]')),view='archives',L=null,lsel=null,lpick='',led=$('led'),lq=$('lq'),lc=$('lc'),lch=$('lchips'),pick='',old=false,worth=false,easy=false,cur=null,seq=[],shown=null,openSer={},LIST=60;
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function btn(c,x,f){var b=el('button',c,x);b.type='button';if(f)b.addEventListener('click',f);return b;}
function link(h,x){var a=el('a','',x);a.href=h;if(/^https?:/.test(h))a.rel='noopener';return a;}
function cap(x){return x.charAt(0).toUpperCase()+x.slice(1);}
function meth(c){return c.method+(c.version?' v'+c.version:'');}
function redname(r){var c=(r.checks||[]).filter(function(c){return c.extent==='all';}).pop();return c?'Nothing found by '+meth(c):S.red[1];}
function label(r){var s=r.status;return s==='red'?redname(r):s==='grey'?cap(M.labels[r.label]):r.label==='found'?S[s][1]:S[s][1]+' · '+M.labels[r.label];}
function dot(r){var m=el('span','vm s-'+r.status,S[r.status][0]);m.setAttribute('aria-hidden','true');return m;}
var ST={open:'not read',part:'partly read',read:'read'},WHY={never:'Never searched',part:'Only partly searched',older:'Searched with an older tool version',disagree:'A full search found nothing, but cipher is reported here'};
function view(r,p){return r.view?r.view.replace('{n:05}',('0000'+p).slice(-5)).replace('{n}',p):'';}
function pct(a,b){var x=100*a/b;return (x>0&&x<1?'under 1':Math.round(x))+'%';}
function facts(r){var n=r.images,f=[],full=(r.checks||[]).some(function(c){return c.extent==='all';});
 if(full)f.push(n?'All '+n+' images searched':'Whole volume searched');
 else if(r.seen)f.push(n?r.seen+' of '+n+' images looked at ('+pct(r.seen,n)+')':r.seen+' images looked at');
 else if((r.checks||[]).length)f.push('Partly searched');else f.push(r.offline?'Not online: needs a visit or an order':r.online?'Not searched · images online':'Not searched');
 if(r.prog&&!full)f.push('a program scored '+(r.prog>=1?'every image':'about '+Math.round(r.prog*100)+'% of the images'));
 if(r.cp)f.push('cipher on at least '+r.cp.length+' image'+(r.cp.length===1?'':'s'));if(r.fl)f.push(r.fl.length+' flagged, not checked');
 if(r.easy)f.push('easy start: some cipher here is already solved');return f.join(' · ');}
function strip(r){var n=r.images;if(!n||!(r.seen||r.prog||r.cp||r.fl))return null;var s=el('div','vstrip');s.setAttribute('role','img');s.setAttribute('aria-label',facts(r));
 if(r.prog){var p=el('span','vprog');p.style.width=Math.min(100,r.prog*100)+'%';s.append(p);}
 if(r.seen){var e=el('span','vseen');e.style.width=Math.max(.6,Math.min(100,100*r.seen/n))+'%';s.append(e);}
 [['cp','cipher'],['fl','flagged']].forEach(function(k){(r[k[0]]||[]).forEach(function(p){var h=view(r,p),t=el(h?'a':'span','vtick t-'+k[0]);if(h){t.href=h;t.rel='noopener';t.setAttribute('aria-label','Image '+p+', '+k[1]);}t.title='Image '+p+': '+k[1];t.style.left=(100*(p-.5)/n)+'%';s.append(t);});});
 return s;}
function pages(r,k,lab){var ps=r[k];if(!ps)return null;var x=el('li');x.append(el('b','',lab+': '));ps.slice(0,40).forEach(function(p,i){var h=view(r,p);if(i)x.append(', ');x.append(h?link(h,String(p)):String(p));});if(ps.length>40)x.append(' and '+(ps.length-40)+' more');return x;}

/* the slip: everything known about one volume */
function detail(r){
 var d=el('div','vd s-'+r.status),t=el('p','vtag');t.append(dot(r),label(r));
 var x=btn('vx','×',function(){choose(null);});x.setAttribute('aria-label','Close');
 d.append(x,t,el('h3','vmark',r.mark));
 var m=[r.title,r.date,r.images?r.images+' images':''].filter(Boolean).join(' · ');if(m)d.append(el('p','vt',m));
 d.append(el('p','vwhere',[r.series,M.archives[r.archive].filter(Boolean).join(', ')].join(' · ')));
 d.append(el('p','vfacts',facts(r)));var sp=strip(r);if(sp)d.append(sp);
 var a=el('p','vact');if(r.link){var go=link(r.link,'Open at the archive');go.className='vgo';a.append(go);}
 var i=seq.indexOf(r),pv=btn('vstep','‹ Previous',function(){step(-1);}),nx=btn('vstep','Next ›',function(){step(1);});pv.disabled=i<1;nx.disabled=i<0||i>=seq.length-1;a.append(pv,nx);d.append(a);
 var u=el('ul','vwhyl');
 (r.items||[]).forEach(function(i){var x=el('li');x.append(el('b','',i.v?'Cipher, '+ST[i.s]+': ':'Reported cipher, '+ST[i.s]+': '),i.h?link(i.h,i.t):document.createTextNode(i.t));u.append(x);});
 (r.checks||[]).forEach(function(c){var x=el('li');
  x.append(el('b','',(c.result==='none'?'Searched, nothing seen: ':c.result==='flagged'?'Flagged, not checked closely: ':'Searched, cipher seen'+(c.state==='read'?' with its meaning':'')+': ')));
  var f=[meth(c),c.pages||(c.views?(c.extent==='all'?'all ':'part of ')+c.views+' views':''),c.flagged!=null?c.flagged+' flagged':'',c.pieces!=null?c.pieces+' pieces confirmed':'',c.witness?'test volume, chosen because it has no cipher':''].filter(Boolean).join('; ')+'. ';
  x.append(f+(c.note?c.note+' ':'')+(c.limit||'')+' '+c.by+', '+c.date+'. ');if(c.catalogue)x.append(link('solve/'+c.catalogue+'.html','Catalogue '+c.catalogue),' ');if(c.h)x.append(link(c.h,'Notes'));u.append(x);});
 [pages(r,'cp','Images with cipher (at least)'),pages(r,'fl','Images flagged, not checked')].forEach(function(x){if(x)u.append(x);});
 if(r.worth){var w=el('li');w.append(el('b','','Still worth searching: '),r.worth.map(function(k){return WHY[k];}).join('; ')+'.');u.append(w);}
 if(u.children.length){d.append(el('h4','','Why this color'),u);}
 return d;}
function lrow(r,off){var li=el('li'),b=btn('vr s-'+r.status+(off?' off':'')),t=el('span','vrt');b.dataset.i=r._i;
 t.append(el('b','',r.mark),el('span','',[label(r),r.title,r.date].filter(Boolean).join(' · ')));b.append(dot(r),t);li.append(b);return li;}
function empty(){var d=el('div','vempty');d.append(el('h3','','Pick a spine'),el('p','','Every spine is one volume. Pick one to see what is known about it and to open it at the archive.'),btn('vgo','Pick a volume for me',dice));
 var nx=(M.next||[]).map(function(i){return byId[i];}).filter(Boolean).slice(0,5);
 if(nx.length){d.append(el('h4','','Good ones to start with'));var u=el('ul','vl');nx.forEach(function(r){u.append(lrow(r));});
  u.addEventListener('click',function(e){var t=e.target.closest('[data-i]');if(t)goTo(D[t.dataset.i]);});d.append(u);}
 return d;}
function paint(){pane.textContent='';pane.append(view==='shelves'?(cur?detail(cur):empty()):lsel?(lsel.t==='a'?aslip(L.aBy[lsel.id]):sslip(L.sBy[lsel.id])):lempty());pane.scrollTop=0;document.body.classList.toggle('v-open',!!(view==='shelves'?cur:lsel));}
function mark(){[].forEach.call(box.querySelectorAll('.sel'),function(e){e.classList.remove('sel');});if(!cur)return null;var t=box.querySelector('[data-i="'+cur._i+'"]');if(t)t.classList.add('sel');return t;}
function choose(r,where){cur=r||null;paint();var t=mark();document.body.classList.toggle('v-open',!!cur);save();if(t&&where)t.scrollIntoView({block:where});}
function step(d){var n=seq[seq.indexOf(cur)+d];if(n)choose(n,'nearest');}
function clear(){pick='';old=worth=easy=false;q.value='';sel.value='';}
function goTo(r){if(!shown||!shown.has(r)){clear();render();}choose(r,'center');}
function dice(){if(view!=='shelves'){show('shelves',dice);return;}var on=pick||q.value.trim()||old||worth||easy||sel.value,pool=on?seq.filter(function(r){return r.worth&&r.online;}):(M.next||[]).map(function(i){return byId[i];}).filter(Boolean);
 if(!pool.length)pool=seq;if(!pool.length)return;var r;do{r=pool[Math.floor(Math.random()*pool.length)];}while(pool.length>1&&r===cur);goTo(r);}

function save(){var p=[];
 if(view==='shelves'){p.push('view=shelves');if(pick)p.push('color='+pick);if(worth)p.push('show=worth');else if(easy)p.push('show=easy');if(sel.value)p.push('archive='+sel.value);if(q.value.trim())p.push('q='+encodeURIComponent(q.value.trim()));if(cur)p.push('v='+encodeURIComponent(cur.id));}
 else{if(view!=='archives')p.push('view='+view);if(lpick)p.push('f='+lpick);if(lq.value.trim())p.push('find='+encodeURIComponent(lq.value.trim()));if(lsel)p.push(lsel.t+'='+encodeURIComponent(lsel.id));}
 try{history.replaceState(null,'',p.length?'#'+p.join('&'):location.pathname+location.search);}catch(x){}}
var want=null;
function load(){var h=location.hash.slice(1);if(h.indexOf('=')<0)return;h.split('&').forEach(function(kv){var i=kv.indexOf('='),k=kv.slice(0,i),x=kv.slice(i+1);try{x=decodeURIComponent(x);}catch(e){}
 if(k==='view'&&/^(archives|sweeps|gaps|shelves)$/.test(x))view=x;
 if(k==='color'&&S[x]){pick=x;view='shelves';}if(k==='show'){worth=x==='worth';easy=x==='easy';view='shelves';}if(k==='archive'&&M.archives[x]){sel.value=x;view='shelves';}if(k==='q'){q.value=x;view='shelves';}if(k==='v'){want=x;view='shelves';}
 if(k==='f')lpick=x;if(k==='find')lq.value=x;if(k==='a'||k==='s')lsel={t:k,id:x};});}
function txt(r){return r._t||(r._t=[r.mark,r.series,r.title,r.date,M.archives[r.archive].join(' ')].concat((r.items||[]).map(function(i){return i.t;})).join(' ').toLowerCase());}
function known(rs){return rs.filter(function(r){return r.status!=='grey'||r.label==='part';}).length;}
function nvol(n){return n.toLocaleString('en')+' volume'+(n===1?'':'s');}
function render(){
 var s=q.value.trim().toLowerCase(),base=D.filter(function(r){return (!sel.value||r.archive===sel.value)&&(!s||txt(r).indexOf(s)>=0);}),f=base.filter(function(r){return (!pick||r.status===pick)&&(!old||r.older)&&(!worth||r.worth&&r.online)&&(!easy||r.easy);});
 var active=!!(pick||s||old||worth||easy),asList=active&&f.length<=LIST;shown=new Set(f);seq=[];
 chips.forEach(function(c){c.setAttribute('aria-pressed',c.dataset.s===pick?'true':'false');c.querySelector('b').textContent=base.filter(function(r){return r.status===c.dataset.s;}).length.toLocaleString('en');});
 cnt.textContent=(f.length<D.length?f.length.toLocaleString('en')+' of ':'')+nvol(D.length);rst.hidden=!(active||sel.value);
 vworth.setAttribute('aria-pressed',worth?'true':'false');veasy.setAttribute('aria-pressed',easy?'true':'false');if(vold)vold.setAttribute('aria-pressed',old?'true':'false');box.textContent='';
 if(!f.length)box.append(el('p','vnone','No volume matches. Try fewer filters.'));
 Object.keys(M.archives).forEach(function(a){
  if(sel.value&&sel.value!==a)return;
  var g={},gh={},nh=0,na=0;D.forEach(function(r){if(r.archive!==a)return;na++;(g[r.series]=g[r.series]||[]).push(r);if(shown.has(r)){nh++;(gh[r.series]=gh[r.series]||[]).push(r);}});if(!nh)return;
  var sec=el('section','varch'),h=el('h3','',M.archives[a].filter(Boolean).join(', '));h.append(el('span','vn',(nh<na?nh.toLocaleString('en')+' of ':'')+nvol(na)));sec.append(h);
  if(M.req[a]){var rp=el('p','vreq',M.req[a][0]+' piece'+(M.req[a][0]===1?'':'s')+' here cannot be had online. ');rp.append(link(M.req[a][1],'Go in person, or order'));sec.append(rp);}
  Object.keys(gh).sort(function(x,y){return known(g[y])-known(g[x])||g[y].length-g[x].length||(x<y?-1:1);}).forEach(function(k){
   var key=a+'|'+k,lst=asList||!!openSer[key],row=el('div','vsr'),iv=M.inv[k],kn=known(g[k]),body;
   var nm=btn('vsn','',function(){openSer[key]=!openSer[key];render();});nm.setAttribute('aria-expanded',lst?'true':'false');nm.title=lst?'Show as spines':'List these volumes';
   nm.append(el('b','',k),el('span','vn',nvol(g[k].length)+(kn?' · '+kn+' searched or with cipher':'')+(iv?' · the archive holds '+iv[0].toLocaleString('en')+', '+iv[1]+' online':'')));
   if(lst){body=el('ul','vl');(asList?gh[k]:g[k]).forEach(function(r){var on=shown.has(r);body.append(lrow(r,active&&!on));if(on)seq.push(r);});}
   else{body=el('div','vsp');g[k].forEach(function(r){var on=shown.has(r),i=el('i','s-'+r.status+(active&&!on?' off':''));i.dataset.i=r._i;body.append(i);if(on)seq.push(r);});}
   row.append(nm,body);sec.append(row);});
  box.append(sec);});
 if(s&&f.length===1&&cur!==f[0]){cur=f[0];document.body.classList.add('v-open');}
 paint();mark();save();}
box.addEventListener('click',function(e){var t=e.target.closest('[data-i]');if(t)choose(D[t.dataset.i]);});
box.addEventListener('mouseover',function(e){var t=e.target.closest('i[data-i]');if(!t){tip.hidden=true;return;}var r=D[t.dataset.i],b=t.getBoundingClientRect();tip.textContent='';tip.append(el('b','',r.mark),el('span','',label(r)));tip.hidden=false;
 tip.style.left=Math.max(8,Math.min(b.left-12,innerWidth-tip.offsetWidth-8))+'px';tip.style.top=(b.top-tip.offsetHeight-8)+'px';});
box.addEventListener('mouseleave',function(){tip.hidden=true;});addEventListener('scroll',function(){tip.hidden=true;},{passive:true});
document.addEventListener('keydown',function(e){if(/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName))return;if(view!=='shelves'){if(e.key==='Escape'&&lsel)lpickSel(null);return;}if(!cur)return;if(e.key==='ArrowRight'){e.preventDefault();step(1);}else if(e.key==='ArrowLeft'){e.preventDefault();step(-1);}else if(e.key==='Escape')choose(null);});
chips.forEach(function(c){c.addEventListener('click',function(){pick=pick===c.dataset.s?'':c.dataset.s;render();});});
var tm=0;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(render,120);});sel.addEventListener('change',render);
vworth.addEventListener('click',function(){worth=!worth;if(worth)easy=false;render();});veasy.addEventListener('click',function(){easy=!easy;if(easy)worth=false;render();});
rst.addEventListener('click',function(){clear();render();});
if(vold)vold.addEventListener('click',function(){old=!old;render();});
$('vdice').addEventListener('click',dice);
if('ResizeObserver' in window)new ResizeObserver(function(){document.body.style.setProperty('--vtb',tool.offsetHeight+'px');}).observe(tool);

/* the ledger: archives, sweeps and open gaps, from coverage-sweeps.json */
var DEPTH={volumes:['Volume by volume',3],paged:['Paged through',2],catalogue:['Catalogue searched',1],none:['No sweep on record',0]},LEVEL={paged:'Page by page',catalogue:'Catalogue or portal'},
 GAP={never:'Never swept',blocked:'Tried and blocked',reachable:'Reachable, not looked at',unfinished:'Started, not finished'},MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
function when(d){if(!d)return '';var x=d.split('-');return (x[2]!=='00'?+x[2]+' ':'')+MON[+x[1]-1]+' '+x[0];}
function meter(k){var m=el('span','lm');m.setAttribute('aria-hidden','true');for(var i=1;i<=3;i++)m.append(el('i',i<=DEPTH[k][1]?'on':''));return m;}
function num(n,l){var x=el('span','lnum',n==null?'–':n.toLocaleString('en'));x.dataset.l=l;return x;}
function arow(a){var b=btn('lrow la'),n=el('span','ln'),d=el('span','ldp');b.dataset.a=a.id;n.append(el('b','',a.name),el('span','',[a.city,a.kind!=='archive'&&a.kind!=='unknown'?a.kind:''].filter(Boolean).join(' · ')));d.append(meter(a.depth),DEPTH[a.depth][0]);
 b.append(n,d,num(a.sweeps.length,'sweeps'),num(a.leads,'leads waiting'),num(a.catalogue,'in the catalogue'));return b;}
function srow(s,slim,k){var b=btn('lrow ls'+(slim?' slim':'')),n=el('span','ln');b.dataset.s=s.folder;n.append(el('b','',s.title));
 b.append(el('span','ld',when(s.date)),n);if(!slim)b.append(el('span','ldp',LEVEL[s.level]+(s.blocked?' · blocked':'')));b.append(num(slim?k||null:s.rows,'finds'));return b;}
function head(cols,c){var h=el('div','lhead '+c);h.setAttribute('aria-hidden','true');cols.forEach(function(x){h.append(el('span','',x));});return h;}
function chipset(defs,base,test){lch.textContent='';defs.forEach(function(d){var b=btn('vchip vflag','',function(){lpick=lpick===d[0]?'':d[0];lrender();});b.append(d[1]+' ',el('b','',base.filter(function(x){return test(x,d[0]);}).length.toLocaleString('en')));b.setAttribute('aria-pressed',lpick===d[0]?'true':'false');lch.append(b);});}
function count(n,all,w){lc.textContent=(n<all?n.toLocaleString('en')+' of ':'')+all.toLocaleString('en')+' '+w;}
function sect(t,n){var sec=el('section','varch'),h=el('h3','',t);h.append(el('span','vn',n));sec.append(h);return sec;}
function lrender(){
 var s=lq.value.trim().toLowerCase();led.textContent='';
 function has(){return !s||[].slice.call(arguments).join(' ').toLowerCase().indexOf(s)>=0;}
 if(view==='archives'){
  var base=L.archives.filter(function(a){return has(a.name,a.short,a.city,a.country,a.id);}),t=function(a,k){return a.depth===k;},f=base.filter(function(a){return !lpick||t(a,lpick);}),g={};
  chipset(Object.keys(DEPTH).map(function(k){return [k,DEPTH[k][0]];}),base,t);count(f.length,L.archives.length,'archives');
  f.forEach(function(a){(g[a.country]=g[a.country]||[]).push(a);});
  function w(k){return g[k].reduce(function(x,a){return x+a.sweeps.length;},0);}
  Object.keys(g).sort(function(x,y){return w(y)-w(x)||(x<y?-1:1);}).forEach(function(k){var sec=sect(k,g[k].length+' archive'+(g[k].length===1?'':'s'));sec.append(head(['Archive','Closest search','Sweeps','Leads waiting','In the catalogue'],'la'));
   g[k].sort(function(x,y){return DEPTH[y.depth][1]-DEPTH[x.depth][1]||y.sweeps.length-x.sweeps.length||y.catalogue-x.catalogue;}).forEach(function(a){sec.append(arow(a));});led.append(sec);});
  if(!f.length)led.append(el('p','vnone','No archive matches. Try fewer filters.'));
 }else if(view==='sweeps'){
  var base=L.sweeps.filter(function(x){return has(x.title,x.folder,x.area);}),t=function(x,k){return k==='zero'?x.rows===0:k==='blocked'?x.blocked:x.level===k;},f=base.filter(function(x){return !lpick||t(x,lpick);});
  chipset([['paged','Page by page'],['catalogue','Catalogue or portal'],['zero','Kept nothing'],['blocked','Blocked']],base,t);count(f.length,L.sweeps.length,'sweeps');
  L.areas.forEach(function(k){var rs=f.filter(function(x){return x.area===k;});if(!rs.length)return;var sec=sect(k,rs.length+' sweep'+(rs.length===1?'':'s'));sec.append(head(['Date','Sweep','How','Finds'],'ls'));
   rs.sort(function(x,y){return x.date<y.date?1:x.date>y.date?-1:0;}).forEach(function(x){sec.append(srow(x));});led.append(sec);});
  if(!f.length)led.append(el('p','vnone','No sweep matches. Try fewer filters.'));
 }else{
  var base=L.gaps.filter(function(x){return has(x.source,x.note,x.sweeps.join(' '));}),t=function(x,k){return x.kind===k;},f=base.filter(function(x){return !lpick||t(x,lpick);});
  chipset(Object.keys(GAP).map(function(k){return [k,GAP[k]];}),base,t);count(f.length,L.gaps.length,'open gaps');
  Object.keys(GAP).forEach(function(k){var rs=f.filter(function(x){return x.kind===k;});if(!rs.length)return;var sec=sect(GAP[k],rs.length+' row'+(rs.length===1?'':'s'));
   rs.forEach(function(x){var d=el('div','lgap');d.append(el('b','',x.source),el('p','',x.note));if(x.sweeps.length){var c=el('p','lgs','Recorded by ');x.sweeps.forEach(function(f){if(L.sBy[f]){var b=btn('lchip',when(L.sBy[f].date)||f);b.dataset.s=f;b.title=L.sBy[f].title;c.append(b);}});if(c.children.length)d.append(c);}sec.append(d);});led.append(sec);});
  if(!f.length)led.append(el('p','vnone','No gap matches. Try fewer filters.'));
 }
 paint();lmark();save();}
function lmark(){[].forEach.call(led.querySelectorAll('.sel'),function(e){e.classList.remove('sel');});if(!lsel)return;var t=led.querySelector('.lrow[data-'+lsel.t+'="'+(window.CSS&&CSS.escape?CSS.escape(lsel.id):lsel.id)+'"]');if(t)t.classList.add('sel');}
function lpickSel(x){lsel=x&&(x.t==='a'?L.aBy[x.id]:L.sBy[x.id])?x:null;paint();lmark();save();}
function lempty(){var d=el('div','vempty');d.append(el('h3','','Pick a row'),el('p','','Pick an archive to see every sweep that touched it and what is still open there. Pick a sweep to see what it searched and where its finds are held.'));
 var k=el('dl','lkey');Object.keys(DEPTH).forEach(function(x){var t=el('dt');t.append(meter(x),DEPTH[x][0]);k.append(t,el('dd','',{volumes:'Each volume is followed on the shelves.',paged:'A sweep went through volumes or images page by page.',catalogue:'A catalogue, a portal or a printed finding aid was searched.',none:'Known from the catalogue alone.'}[x]));});d.append(k);return d;}
function shut(){var x=btn('vx','×',function(){lpickSel(null);});x.setAttribute('aria-label','Close');return x;}
function aslip(a){var d=el('div','vd lda'),t=el('p','vtag');t.append(meter(a.depth),DEPTH[a.depth][0]);d.append(shut(),t,el('h3','lname',a.name),el('p','vwhere',[a.city,a.country,a.kind].filter(Boolean).join(' · ')));
 d.append(el('p','vfacts',[a.sweeps.length+' sweep'+(a.sweeps.length===1?'':'s'),a.finds+' find'+(a.finds===1?'':'s')+' kept',a.leads+' lead'+(a.leads===1?'':'s')+' waiting',a.catalogue+' in the catalogue'].join(' · ')));
 if(a.vol){var b=el('span','vmini');ORD.forEach(function(s,i){if(a.vol[i]){var x=el('i','s-'+s);x.style.flexGrow=a.vol[i];b.append(x);}});var tot=a.vol.reduce(function(x,y){return x+y;},0);
  d.append(b,el('p','vfacts',tot.toLocaleString('en')+' volumes on the shelves, '+a.vol[3].toLocaleString('en')+' not fully searched'));var go=btn('vgo','Open its shelves',function(){clear();sel.value=a.cov;show('shelves');});var ap=el('p','vact');ap.append(go);d.append(ap);}
 var l=el('p','llinks');if(a.catalogue)l.append(link('catalogue.html#arch='+a.id+'&status=all','Its catalogue entries'));if(a.url)l.append(link(a.url,'Archive website'));if(l.children.length)d.append(l);
 d.append(el('h4','','Sweeps, with the finds each kept here'));if(a.sweeps.length){var u=el('div','lsl');a.sweeps.forEach(function(f){u.append(srow(L.sBy[f],1,L.sBy[f].found[a.id]));});d.append(u);}else d.append(el('p','vfacts','No sweep is recorded here. The archive is known from the catalogue.'));
 if(a.gaps.length){d.append(el('h4','','Still open here'));var g=el('ul','vwhyl');a.gaps.forEach(function(i){var x=el('li'),y=L.gaps[i];x.append(el('b','',GAP[y.kind]+': '),y.note||y.source);g.append(x);});d.append(g);}
 return d;}
function sslip(s){var d=el('div','vd lda'),t=el('p','vtag',LEVEL[s.level]+(s.blocked?' · blocked':''));d.append(shut(),t,el('h3','lname',s.title),el('p','vwhere',[when(s.date),s.area].filter(Boolean).join(' · ')));
 d.append(el('p','vfacts',s.rows==null?'This sweep kept its finds elsewhere. Its notes say where.':s.rows===0?'It searched and kept no finds.':s.rows+' find'+(s.rows===1?'':'s')+' kept'+(s.images?' · images seen for '+s.images:' · none seen as images')));
 var go=link(M.repo+'/tree/main/research/'+s.folder,'Read the sweep notes');go.className='vgo';var ap=el('p','vact');ap.append(go);d.append(ap);
 var ids=Object.keys(s.found).filter(function(k){return k!=='unidentified'&&L.aBy[k];}),nm=s.named.filter(function(k){return L.aBy[k];});
 function alist(h,ks,n){d.append(el('h4','',h));var u=el('div','lsl');ks.forEach(function(k){var b=btn('lrow slim'),x=el('span','ln');b.dataset.a=k;x.append(el('b','',L.aBy[k].name));b.append(x);if(n)b.append(num(s.found[k],'finds'));u.append(b);});d.append(u);}
 if(ids.length)alist('Where its finds are held',ids,1);if(s.found.unidentified)d.append(el('p','vfacts',s.found.unidentified+' find'+(s.found.unidentified===1?'':'s')+' with no archive matched yet.'));
 if(nm.length)alist('Archives it names',nm,0);
 var gs=L.gaps.filter(function(g){return g.sweeps.indexOf(s.folder)>=0;});if(gs.length){d.append(el('h4','','Gaps it recorded'));var g=el('ul','vwhyl');gs.forEach(function(y){var x=el('li');x.append(el('b','',y.source+': '),y.note||GAP[y.kind]);g.append(x);});d.append(g);}
 return d;}
function pickFrom(e){var t=e.target.closest('[data-a],[data-s]');if(!t||t.dataset.i)return;lpickSel(t.dataset.a?{t:'a',id:t.dataset.a}:{t:'s',id:t.dataset.s});}
led.addEventListener('click',pickFrom);pane.addEventListener('click',function(e){if(view!=='shelves')pickFrom(e);});
var lt=0;lq.addEventListener('input',function(){clearTimeout(lt);lt=setTimeout(lrender,120);});
function getL(){return L?Promise.resolve():fetch('coverage-sweeps.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){L=j;L.aBy={};L.sBy={};L.archives.forEach(function(a){L.aBy[a.id]=a;});L.sweeps.forEach(function(x){L.sBy[x.folder]=x;});if(lsel&&!(lsel.t==='a'?L.aBy[lsel.id]:L.sBy[lsel.id]))lsel=null;});}
function getD(){return D.length?Promise.resolve():fetch('coverage-data.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){D=j;D.forEach(function(r,i){r._i=i;byId[r.id]=r;});});}
var views=[].slice.call(document.querySelectorAll('.vview'));
function show(v,then){if(v!==view){lpick='';lsel=null;}view=v;var sh=v==='shelves';
 views.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.view===v?'true':'false');});
 [].forEach.call(document.querySelectorAll('.vset'),function(x){x.hidden=(x.dataset.set==='shelves')!==sh;});
 [].forEach.call(document.querySelectorAll('.vnote[data-note]'),function(x){x.hidden=x.dataset.note!==v;});
 led.hidden=sh;box.hidden=!sh;
 getL().then(function(){return sh?getD():null;}).then(function(){
  if(sh){if(want){cur=byId[want]||null;want=null;render();var t=mark();if(t)t.scrollIntoView({block:'center'});}else render();}else lrender();
  if(then)then();}).catch(function(){(sh?box:led).textContent='The list could not be loaded. Please reload the page.';});}
views.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.view);});});
load();show(view);window.addEventListener('hashchange',function(){lsel=null;lpick='';cur=null;view='archives';load();show(view);});
})();
'''
