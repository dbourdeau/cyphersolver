"""docs/credits.html: the credits ledger, one row per write-up, newest first: how its text was obtained, who solved it,
who checked it, the models named, and the day it went up.  Built from the pages (_build_site.py PAGES, with their
folders and credits) and the profiles; called by _build_site.py.  Nothing in it is typed by hand except the prose.
"""
import html, collections
import _credits as CR
import _methods as M
import _people_pages as PP

e = lambda s: html.escape(str(s), quote=True)
SOLVER_ROLES = ('solution', 'new cipher with solution')
# the filter groups, by outcome method
GROUP = {**{m: 'key' for m in M.KEY_RECOVERED}, M.EXT_KEY: 'ext', M.KNOWN: 'ext', M.DECIPH: 'ext', M.NOT: 'no', M.NA: 'na'}


def names(ws, reg):
    out = []
    for w in dict.fromkeys(ws):
        c = reg.get(w)
        if not c: continue
        out.append(f'<a href="{PP.href(w)}">{e(c["name"])}</a>' if c.get('kind') in ('person', 'lead') else e(c['name']))
    return ', '.join(out)


def rows(pages, profiles, reg, dates, skip=()):
    lead = next((c for c in reg.values() if c.get('kind') == 'lead'), None)
    out = []
    for p in pages:
        if p['slug'] in skip or not p.get('folders'): continue
        crs = p.get('credits') or []
        solvers = [c['who'] for c in crs if c['role'] in SOLVER_ROLES and reg.get(c['who'], {}).get('kind') == 'person']
        earlier = [c['who'] for c in crs if c['role'] in ('prior solution', 'key or decipherment used')]
        checkers = [c['who'] for c in crs if c['role'] == 'verification' and reg.get(c['who'], {}).get('kind') == 'person']
        m = p.get('method')
        if solvers:
            by = names(solvers, reg)
            if p.get('provenance') == 'mixed' and lead: by += f', with <a href="{PP.href(lead["id"])}">the project</a>'
        elif m in (M.NOT, M.NA):
            by = '<span class="cmuted">&ndash;</span>'
        elif lead:
            by = f'<a href="{PP.href(lead["id"])}">the project</a>'
        else:
            by = 'the project'
        if earlier and m in (M.EXT_KEY, M.KNOWN, M.DECIPH):
            by += f'<span class="cmuted"> from the key or reading of {names(earlier, reg)}</span>'
        # models: the solvers' own, else the profile's for the project's own result
        mods = collections.Counter()
        for f in p['folders']:
            prof = profiles.get(f) or {}
            for c in CR.credits_of(prof):
                if c['who'] in solvers and c['role'] in SOLVER_ROLES:
                    mods.update(PP.models_in(PP.their_text(c.get('note', ''))))
            if CR.provenance_of(prof) in ('contributed', 'project'):
                for x in ((prof.get('conditions') or {}).get('models') or []):
                    if isinstance(x, str): mods.update(PP.models_in(PP.their_text(x) if solvers else x))
        d = (dates.get(p['slug']) or {}).get('first') or ''
        out.append(dict(p=p, by=by, chk=names(checkers, reg), mods=PP.models_short(mods, 3), d=d, g=GROUP.get(m, 'other'),
                        out=bool(solvers or checkers or p.get('provenance') != 'project')))
    return sorted(out, key=lambda r: (r['d'], r['p']['slug']), reverse=True)


LEDGER_JS = r'''<script>(()=>{const t=document.getElementById('ledger');if(!t)return;const rs=[...t.tBodies[0].rows],q=document.getElementById('lq'),
more=document.getElementById('lmore'),n=document.getElementById('ln');let g='all',o=false,lim=60;
function run(){const s=q.value.trim().toLowerCase();let k=0,shown=0;rs.forEach(r=>{const ok=(g==='all'||r.dataset.g===g)&&(!o||r.dataset.o==='1')&&(!s||r.textContent.toLowerCase().includes(s));
 if(ok)k++;const v=ok&&k<=lim;r.hidden=!v;if(v)shown++});n.textContent=k===rs.length?rs.length+' write-ups':k+' of '+rs.length+' write-ups';more.hidden=k<=lim;more.textContent='Show '+Math.min(100,k-lim)+' more'}
document.querySelectorAll('.lfilt [data-g]').forEach(b=>b.addEventListener('click',()=>{g=b.dataset.g;lim=60;document.querySelectorAll('.lfilt [data-g]').forEach(x=>x.setAttribute('aria-pressed',x===b));run()}));
document.getElementById('lo').addEventListener('change',e=>{o=e.target.checked;lim=60;run()});q.addEventListener('input',()=>{lim=60;run()});
more.addEventListener('click',()=>{lim+=100;run()});run()})();</script>'''


def page(pages, profiles, reg, dates, version, skip=()):
    rs = rows(pages, profiles, reg, dates, skip)
    cnt = collections.Counter(r['g'] for r in rs)
    n_out = sum(r['out'] for r in rs)
    body = ''.join(
        f'<tr data-g="{r["g"]}" data-o="{int(r["out"])}"><td class="lt"><a href="{r["p"]["slug"]}.html">{r["p"]["title"]}</a>'
        f'<span class="cmuted"> {r["p"]["year"]}</span></td><td><span class="st {r["p"]["st"]}">{r["p"]["stt"]}</span></td>'
        f'<td>{r["by"]}</td><td>{r["chk"] or "<span class=cmuted>&ndash;</span>"}</td><td class="mdl">{e(r["mods"]) or "<span class=cmuted>&ndash;</span>"}</td>'
        f'<td class="n">{PP.day(r["d"]) if r["d"] else ""}</td></tr>\n' for r in rs)
    btn = lambda g, lab, n: f'<button type="button" data-g="{g}" aria-pressed="{str(g == "all").lower()}">{lab} <span>{n}</span></button>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Credits ledger &mdash; every result, who obtained it and how</title>
<meta name="description" content="Every write-up with a profile in the ledger of historical ciphers, newest first: how its text was obtained, who solved it, who checked it, and the AI models named.">
<link rel="stylesheet" href="style.css?v={version}">
</head>
<body id="top">
<!-- site:nav -->

<section class="hero">
  <p class="kicker"><a href="contributors.html">Contributors</a> &middot; {len(rs):,} write-ups</p>
  <h1>Credits ledger</h1>
  <p class="sub">Every write-up whose targets have a profile ({len(rs):,} of them), in one table, newest first: how the text was obtained, who obtained it, who checked it independently, and the AI models named in the work.</p>
  <p class="meta">Daniel Bourdeau and contributors</p>
</section>

<main>
<div class="callout">
<p><b>Credit policy.</b> A result is credited to the person who sent it: the solver named in the target&rsquo;s profile, from the pull request, issue or e-mail that brought it. Where no outside solver is named, the result is the project&rsquo;s own, made with Claude. A reading that used someone else&rsquo;s key or decipherment names them too. A check is an independent decipherment of a passage by someone outside the project. The record lives in each target&rsquo;s <code>profile.json</code> (<code>outcome.credits</code>) and in the public git history; <a href="contribute.html">how to contribute</a>, and <a href="corrections.html">corrections</a> when a credit was wrong.</p>
<p><b>Not every row is the same kind of result.</b> The badge says how the text was obtained (<a href="glossary.html">the methods</a>): a key recovered here by cryptanalysis is a new result; a known key applied, or an existing decipherment transcribed, is not a new break, and a &ldquo;not solved&rdquo; row is an attempt closed with its reasons. {n_out:,} rows involve an outside contributor. Surveys, and the few write-ups whose targets carry no profile, are not listed; <a href="writeups.html">all write-ups</a> has them.</p>
</div>

<div class="lfilt" role="group" aria-label="Filter the ledger">
{btn('all', 'All', len(rs))}{btn('key', 'Key recovered here', cnt['key'])}{btn('ext', 'Existing key or reading', cnt['ext'])}{btn('no', 'Not solved', cnt['no'])}{btn('na', 'Not applicable', cnt['na'])}
<label class="lo"><input type="checkbox" id="lo"> with outside contributors only</label>
<input type="search" id="lq" placeholder="Filter by name, cipher, model&hellip;" aria-label="Filter the ledger">
<span class="cmuted" id="ln" aria-live="polite"></span>
</div>
<div class="tw wide"><table class="ctable ledger" id="ledger">
<thead><tr><th>Write-up</th><th>How</th><th>Solved by</th><th>Checked by</th><th>Models named</th><th class="n">Posted</th></tr></thead>
<tbody>
{body}</tbody></table></div>
<p><button type="button" class="btn alt" id="lmore" hidden>Show more</button></p>
</main>
{LEDGER_JS}
<!-- site:footer -->
</body>
</html>
'''


def build_html(pages, profiles, reg, dates, version, skip=()):
    (CR.HERE / 'credits.html').write_text(page(pages, profiles, reg, dates, version, skip), encoding='utf-8')
    return len(rows(pages, profiles, reg, dates, skip))
