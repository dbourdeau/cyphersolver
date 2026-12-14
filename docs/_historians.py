"""Curated research invitations and publications, keyed by write-up slug."""
import json
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE.parent / 'historian_projects.json').read_text(encoding='utf-8'))
PROJECTS = {p['slug']: p for p in DATA['projects']}


def link(url, label):
    parts = urlsplit(url)
    if parts.scheme != 'https' or not parts.hostname:
        raise ValueError(url)
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def invitation(slug):
    if slug not in PROJECTS:
        return ''
    p = PROJECTS[slug]
    return (f'<!-- historian:start --><aside><b>For historians</b> · {escape(p["question"])} '
            f'<a href="historians.html#{slug}">Explore this research project →</a></aside>\n<!-- historian:end -->\n')


def card(project):
    p = {k: escape(v) for k, v in project.items()}
    slug = p['slug']
    if not (HERE / p['image']).is_file() or 'id="texts"' not in (HERE / f'{slug}.html').read_text(encoding='utf-8'):
        raise ValueError(f'Missing manuscript illustration or text for {slug}')
    return f"""<article id="{slug}" class="study">
<img class="sample" loading="lazy" src="{p['image']}" alt="">
<div class="study-body">
<p class="locator">{p['date']} · {p['region']} · {p['language']}</p>
<h3>{p['title']}</h3>
<p class="shelf">{link(project['source'], project['archive'])}</p>
<p><b>Reading · {p['reading']}</b><br>{p['context']}</p>
<p><b>Research · {p['status']}</b><br>{p['question']}</p>
<p class="field">{p['expertise']}</p>
<div class="study-links"><a href="{slug}.html#texts">Full text</a><a href="{slug}.html">Decipherment</a>
<a href="#contact" data-topic="{slug}">Discuss this project →</a></div>
</div></article>"""


def publication(item):
    evidence = ' · '.join(f'<a href="{slug}.html">{escape(PROJECTS[slug]["title"])}</a>'
                          for slug in item['projects'])
    return (f'<article><h3>{link(item["url"], item["title"])}</h3>'
            f'<p>{escape(item["authors"])} · <i>{escape(item["venue"])}</i> · {escape(item["year"])}</p>'
            f'<p>{escape(item["abstract"])}</p><p>Source documents · {evidence}</p></article>')


def build(pages):
    if len(PROJECTS) != len(DATA['projects']) or PROJECTS.keys() - {p['slug'] for p in pages}:
        raise ValueError('Each historian project needs a distinct write-up slug')
    studies = '\n'.join(map(card, PROJECTS.values()))
    works = '\n'.join(map(publication, DATA['publications']))
    options = ''.join(f'<option value="{slug}">{escape(p["title"])}</option>' for slug, p in PROJECTS.items())
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>For historians · Research and publish with Cyphersolver</title>
<meta name="description" content="Explore deciphered manuscripts, help identify people and events, and collaborate on historical articles and editions with Cyphersolver.">
<link rel="stylesheet" href="style.css">
</head>
<body id="top" class="pg-historians">
<!-- site:nav -->
<section class="hero">
  <p class="kicker">For historians · Research partnerships</p>
  <h1>Help us write the history behind the ciphers</h1>
  <p class="sub">A dispatch hides a name behind a number. A love poem survives in an unfamiliar alphabet. Help us place these texts in their time and publish what you find.</p>
  <div class="jump"><a href="#projects">Explore research opportunities ↓</a><a href="#contact" data-topic="">Propose a collaboration →</a></div>
</section>
<main>
<h2 id="projects">Research opportunities</h2>
<p>Choose a question below or bring a document of your own. We welcome independent scholars, students, archivists and university teams. No programming, cryptography or GitHub account is needed.</p>
<div class="studies">
{studies}
</div>
<h2 id="partnership">How we work together</h2>
<p>We provide archival references, transcriptions, keys and the evidence behind each reading. We can test a suggested name against the cipher or revisit an uncertain passage with you. You bring knowledge of the language, people, archives and scholarship that can change how we read the document.</p>
<ul>
<li><b>Send a lead.</b> A citation, a corrected date or a name in a related letter can settle a question. Tell us where to check it and how to credit you.</li>
<li><b>Study a document.</b> Compare hands, trace provenance, translate a passage or write a commentary for the <a href="writeups.html">collection</a>.</li>
<li><b>Lead a publication.</b> Propose an article, critical edition or conference paper. We can supply a technical account and help verify the text.</li>
<li><b>Bring a collection.</b> Archives, seminars and research groups can start with one sample and plan a larger study, thesis or grant proposal together.</li>
</ul>
<h2 id="publishing">Publication and credit</h2>
<p>Historians can lead the research and writing. Before work begins, we agree on responsibilities, venue, timing, author order and what will remain private until submission. Public readings stay public. We welcome independent studies citing the archive, the write-up and the people behind it.</p>
<p>We check prior editions and scholarship before claiming a discovery. We distinguish AI-assisted work, human verification and historical interpretation, mark uncertain readings, and follow archive and reproduction conditions. Please check permissions before sending images.</p>
<p>Authorship and acknowledgments reflect the work each person contributes. With your agreement we record historical research on the relevant write-up and the <a href="contributors.html">contributors page</a>.</p>
<h2 id="publications">Research and publications</h2>
{works or '<p>Our first collaborations are open for proposals. Published studies will be listed here alongside their source documents. If you have published on a text in the collection, send us the citation or DOI.</p>'}
<h2 id="contact">Propose a collaboration</h2>
<p>Tell us which document interests you, what you would like to investigate, and any relevant languages or experience. Include your name and, if you wish, your affiliation.</p>
<div class="enquiry" hidden>
<label for="topic">Research project</label>
<select id="topic"><option value="">My own proposal or general inquiry</option>{options}</select>
<a id="compose" href="contribute.html#email">Contact by email →</a>
</div>
<p>Write directly to <img class="email d" src="email-dark.png" alt="d n bourdeau at gmail dot com"><img class="email l" src="email.png" alt="d n bourdeau at gmail dot com"> with the subject “Historical research” and the document reference.</p>
</main>
<!-- site:footer -->
<script src="historians.js"></script>
</body>
</html>
"""
    (HERE / 'historians.html').write_text(page, encoding='utf-8')
