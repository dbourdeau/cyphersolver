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


def build_html(pages):
    sys.path.insert(0, str(HERE.parent / 'tools'))
    import build_coverage as BC
    built = BC.build(); bad = BC.problems(built)
    if bad: raise SystemExit('coverage: ' + '; '.join(bad[:5]))
    d = built['volumes']
    arch = {a: list(v) for a, v in ARCHIVES.items()}
    for r in d:
        if r.get('institution'): arch.setdefault(r['archive'], [r['institution'], ''])
    folder = {f: p['slug'] for p in pages for f in p.get('folders') or []}
    out = []
    for r in d:
        o = {k: r[k] for k in ('id', 'archive', 'series', 'mark', 'status', 'label', 'older', 'title', 'date', 'link', 'images') if r.get(k)}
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
    cards = ''.join(f'<button type="button" class="vcard s-{k}" data-s="{k}" aria-pressed="false"><span class="vm" aria-hidden="true">{m}</span>'
                    f'<b>{n[k]:,}</b><span class="vl">{lab}</span><span class="vd">{desc}</span></button>' for k, m, lab, desc in STATUS)
    meta = json.dumps({'status': {k: [m, lab] for k, m, lab, _ in STATUS}, 'archives': arch, 'labels': LABELS}, ensure_ascii=False)
    old = sum(bool(r.get('older')) for r in d)
    by = {a: collections.Counter(r['status'] for r in d if r['archive'] == a) for a in arch}
    table = ''.join(f'<tr><th scope="row">{html.escape(arch[a][0])}</th>' + ''.join(f'<td>{c[k]:,}</td>' for k, *_ in STATUS) + '</tr>' for a, c in by.items())
    heads = ''.join(f'<th scope="col">{lab}</th>' for _, _, lab, _ in STATUS)
    again = f'<p><button type="button" class="chip" id="vold" aria-pressed="false">Red volumes to search again ({old})</button></p>' if old else ''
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
  <p class="kicker">Trial · {len(arch)} archives · {len(d):,} volumes listed · {n["grey"]:,} not fully searched</p>
  <h1>Sweep coverage</h1>
  <p class="sub">Which old volumes contain secret writing? Each volume below has a color. Pick a color, or open a series to look inside.</p>
</section>

<main class="wrap">
<h2 id="colors">What the colors mean</h2>
<div class="vcards">{cards}</div>
<p class="vnote"><b>Red does not mean &ldquo;no cipher&rdquo;.</b> It means one search, with one method, found nothing. A few cipher words inside a normal letter are easy to miss. Open &ldquo;Why this color?&rdquo; to see the method, the date and the tool version. A catalogue search never makes a volume red.</p>
<p>Anyone can search any volume, at any time. There is nothing to reserve.</p>
{again}
<details class="vtable"><summary>Count by archive</summary><div class="tw"><table><thead><tr><th scope="col">Archive</th>{heads}</tr></thead><tbody>{table}</tbody></table></div></details>

<h2 id="list">Volumes</h2>
<div class="vbar"><input type="search" id="vq" placeholder="Search a shelfmark, name or date" aria-label="Search the volumes">
<select id="va" aria-label="Archive"><option value="">All archives</option>{''.join(f'<option value="{k}">{html.escape(v[0])}</option>' for k, v in arch.items())}</select>
<button type="button" class="chip" id="vr" hidden>Clear filters</button><span id="vc" aria-live="polite"></span></div>
<div id="vols"><p>Loading the volumes&hellip;</p></div>
<noscript><p>This list needs JavaScript. The search records are in <a href="{REPO}/blob/main/sweep_coverage.json">sweep_coverage.json</a>.</p></noscript>

<h2 id="about">About this list</h2>
<p>This is a trial. It lists volumes that the project has listed, searched or worked on, so it is not a full list of any archive. It comes from the <a href="catalogue.html">catalogue</a>, the write-ups, the project&rsquo;s search notes and <a href="{REPO}/blob/main/sweep_coverage.json">the search records</a>. Some volumes are left out on purpose.</p>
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
var M=JSON.parse(document.getElementById('vmeta').textContent),S=M.status,box=document.getElementById('vols'),q=document.getElementById('vq'),
 sel=document.getElementById('va'),rst=document.getElementById('vr'),cnt=document.getElementById('vc'),cards=[].slice.call(document.querySelectorAll('.vcard')),D=[],pick='',old=false,vold=document.getElementById('vold'),ORD=Object.keys(S);
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function link(h,x){var a=el('a','',x);a.href=h;if(/^https?:/.test(h))a.rel='noopener';return a;}
function tag(r){var s=r.status,t=el('span','vtag s-'+s),m=el('span','vm',S[s][0]);m.setAttribute('aria-hidden','true');t.append(m,s==='red'?redname(r):s==='grey'?cap(M.labels[r.label]):r.label==='found'?S[s][1]:S[s][1]+' · '+M.labels[r.label]);return t;}
function cap(x){return x.charAt(0).toUpperCase()+x.slice(1);}
function meth(c){return c.method+(c.version?' v'+c.version:'');}
function redname(r){var c=(r.checks||[]).filter(function(c){return c.extent==='all';}).pop();return 'Nothing found by '+meth(c);}
var ST={open:'not read',part:'partly read',read:'read'};
function row(r){
 var li=el('li','vrow s-'+r.status),h=el('div','vh');h.append(tag(r),r.link?link(r.link,r.mark):el('b','',r.mark));
 var m=[r.title,r.date,r.images?r.images+' images':''].filter(Boolean).join(' · ');if(m)h.append(el('span','vt',m));li.append(h);
 var n=(r.items||[]).length+(r.checks||[]).length;if(!n)return li;
 var d=el('details'),s=el('summary','','Why this color?');d.append(s);var u=el('ul');
 (r.items||[]).forEach(function(i){var x=el('li');x.append(el('b','',i.v?'Cipher, '+ST[i.s]+': ':'Reported cipher, '+ST[i.s]+': '),i.h?link(i.h,i.t):document.createTextNode(i.t));u.append(x);});
 (r.checks||[]).forEach(function(c){var x=el('li');
  x.append(el('b','',(c.result==='none'?'Searched, nothing seen: ':c.result==='flagged'?'Flagged, not checked closely: ':'Searched, cipher seen'+(c.state==='read'?' with its meaning':'')+': ')));
  var f=[meth(c),c.pages||(c.views?(c.extent==='all'?'all ':'part of ')+c.views+' views':''),c.flagged!=null?c.flagged+' flagged':'',c.pieces!=null?c.pieces+' pieces confirmed':'',c.witness?'test volume, chosen because it has no cipher':''].filter(Boolean).join('; ')+'. ';
  x.append(f+(c.note?c.note+' ':'')+(c.limit||'')+' '+c.by+', '+c.date+'. ');if(c.catalogue)x.append(link('solve/'+c.catalogue+'.html','Catalogue '+c.catalogue),' ');if(c.h)x.append(link(c.h,'Notes'));u.append(x);});
 d.append(u);li.append(d);return li;}
function bar(rs){var b=el('span','vmini');b.setAttribute('aria-hidden','true');ORD.forEach(function(s){var n=rs.filter(function(r){return r.status===s;}).length;if(n){var i=el('i','s-'+s);i.style.flexGrow=n;b.append(i);}});return b;}
function save(){var p=[];if(pick)p.push('color='+pick);if(sel.value)p.push('archive='+sel.value);if(q.value.trim())p.push('q='+encodeURIComponent(q.value.trim()));
 try{history.replaceState(null,'',p.length?'#'+p.join('&'):location.pathname+location.search);}catch(x){}}
function load(){var h=location.hash.slice(1);if(h.indexOf('=')<0)return;h.split('&').forEach(function(kv){var i=kv.indexOf('='),k=kv.slice(0,i),v=kv.slice(i+1);try{v=decodeURIComponent(v);}catch(x){}
 if(k==='color'&&S[v])pick=v;if(k==='archive'&&M.archives[v])sel.value=v;if(k==='q')q.value=v;});}
function txt(r){return r._t||(r._t=[r.mark,r.series,r.title,r.date,M.archives[r.archive].join(' ')].concat((r.items||[]).map(function(i){return i.t;})).join(' ').toLowerCase());}
function render(){
 var s=q.value.trim().toLowerCase(),base=D.filter(function(r){return (!sel.value||r.archive===sel.value)&&(!s||txt(r).indexOf(s)>=0);}),f=base.filter(function(r){return (!pick||r.status===pick)&&(!old||r.older);});
 cards.forEach(function(c){c.setAttribute('aria-pressed',c.dataset.s===pick?'true':'false');c.querySelector('b').textContent=base.filter(function(r){return r.status===c.dataset.s;}).length.toLocaleString('en');});
 cnt.textContent=f.length.toLocaleString('en')+' volume'+(f.length===1?'':'s');rst.hidden=!(pick||s||sel.value||old);if(vold)vold.setAttribute('aria-pressed',old?'true':'false');box.textContent='';
 if(!f.length)box.append(el('p','','No volume matches. Try fewer filters.'));
 Object.keys(M.archives).forEach(function(a){
  var rs=f.filter(function(r){return r.archive===a;});if(!rs.length)return;
  var sec=el('section'),h=el('h3','',M.archives[a].filter(Boolean).join(', '));sec.append(h);
  var g={};rs.forEach(function(r){(g[r.series]=g[r.series]||[]).push(r);});
  function known(k){return g[k].filter(function(r){return r.status!=='grey'||r.label==='part';}).length;}
  Object.keys(g).sort(function(x,y){return known(y)-known(x)||g[y].length-g[x].length||(x<y?-1:1);}).forEach(function(k){
   var d=el('details','vser'),sm=el('summary');sm.append(el('b','',k),el('span','vn',g[k].length+' volume'+(g[k].length===1?'':'s')),bar(g[k]));d.append(sm);
   function fill(){if(d.dataset.f)return;d.dataset.f=1;var u=el('ul','vlist');g[k].slice().sort(function(x,y){return ORD.indexOf(x.status)-ORD.indexOf(y.status);}).forEach(function(r){u.append(row(r));});d.append(u);}
   d.addEventListener('toggle',function(){if(d.open)fill();});if(f.length<=40){fill();d.open=true;}sec.append(d);});
  box.append(sec);});
 save();}
cards.forEach(function(c){c.addEventListener('click',function(){pick=pick===c.dataset.s?'':c.dataset.s;render();});});
q.addEventListener('input',render);sel.addEventListener('change',render);
rst.addEventListener('click',function(){pick='';old=false;q.value='';sel.value='';render();});
if(vold)vold.addEventListener('click',function(){old=!old;render();});
fetch('coverage-data.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){D=j;load();render();}).catch(function(){box.textContent='The list could not be loaded. Please reload the page.';});
})();
'''
