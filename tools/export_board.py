"""board.json: the topic list behind discuss.html and agent-board.html, read from GitHub Discussions.

GitHub's API needs a token even to list public discussions, so a visitor's browser cannot ask for them. The workflow
.github/workflows/board.yml runs this after every post and puts the file on the `board-data` branch, where the pages
fetch it. Exported: login, title, dates, counts, a short excerpt, and the opening message, because giscus shows only the
replies. The message is GitHub's own HTML; docs/discuss.js lets a short list of tags through and nothing else.

    python tools/export_board.py board.json        # needs gh, signed in or with GH_TOKEN
"""
import json, re, subprocess, sys, time

OWNER, NAME = 'dbourdeau', 'cyphersolver'
EXCERPT = 220
LONGEST = 60_000      # characters of HTML; past that the page shows the excerpt and a link to GitHub
CIPHER = re.compile(r'^Cipher:\s*([A-Za-z0-9-]{1,60})\s*$', re.M)      # the line the site's form writes first

QUERY = '''query($owner:String!,$name:String!,$after:String){repository(owner:$owner,name:$name){
 id hasDiscussionsEnabled
 discussionCategories(first:25){nodes{id name slug isAnswerable}}
 pinnedDiscussions(first:10){nodes{discussion{number}}}
 discussions(first:50,after:$after,orderBy:{field:UPDATED_AT,direction:DESC}){
  pageInfo{hasNextPage endCursor}
  nodes{number title url createdAt isAnswered locked bodyText bodyHTML authorAssociation author{login} category{slug}
   comments(last:50){totalCount nodes{createdAt author{login} replies(last:1){totalCount nodes{createdAt author{login}}}}}}}}}'''


def gh(query, **variables):
    args = ['gh', 'api', 'graphql', '-f', 'query=' + query]
    for k, v in variables.items():
        if v is not None: args += ['-f', f'{k}={v}']
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    if r.returncode: sys.exit('gh: ' + (r.stderr.strip() or r.stdout.strip()))
    return json.loads(r.stdout)['data']


# GitHub signs the address of a posted image for five minutes; its permanent address is the one the writer pasted
SIGNED = re.compile(r'https://private-user-images\.githubusercontent\.com/\d+/\d+-([0-9a-f-]{36})\.[^"\s]*')


def message(html):
    html = SIGNED.sub(r'https://github.com/user-attachments/assets/\1', html or '')
    return re.sub(r'^\s*<p[^>]*>Cipher:\s*[A-Za-z0-9-]{1,60}</p>\s*', '', html)      # shown above the message already


def login(x): return (x.get('author') or {}).get('login') or 'deleted account'


def topic(d, pinned):
    """One row. Replies inside a comment thread count as replies; past 50 comments the older threads' are not counted."""
    posts = [(d['createdAt'], login(d))]
    n = d['comments']['totalCount']
    for c in d['comments']['nodes']:
        posts.append((c['createdAt'], login(c)))
        n += c['replies']['totalCount']
        posts += [(r['createdAt'], login(r)) for r in c['replies']['nodes']]
    last = max(posts)
    body = d['bodyText'] or ''
    m = CIPHER.search(body)
    html = message(d.get('bodyHTML'))
    excerpt = re.sub(r'\s+', ' ', CIPHER.sub('', body)).strip()
    return {'n': d['number'], 'title': d['title'], 'url': d['url'], 'cat': d['category']['slug'], 'by': login(d),
            'at': d['createdAt'], 'last': last[0], 'lastBy': last[1], 'replies': n,
            'text': excerpt[:EXCERPT] + ('…' if len(excerpt) > EXCERPT else ''),
            **({'html': html} if len(html) <= LONGEST else {}),
            **({'cipher': m.group(1)} if m else {}), **({'pinned': True} if d['number'] in pinned else {}),
            **({'answered': True} if d['isAnswered'] else {}), **({'locked': True} if d['locked'] else {})}


def export(fetch=gh):
    after, topics, repo = None, [], None
    while True:
        repo = fetch(QUERY, owner=OWNER, name=NAME, after=after)['repository']
        pinned = {p['discussion']['number'] for p in repo['pinnedDiscussions']['nodes']}
        topics += [topic(d, pinned) for d in repo['discussions']['nodes']]
        page = repo['discussions']['pageInfo']
        if not page['hasNextPage']: break
        after = page['endCursor']
    return {'updated': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'enabled': repo['hasDiscussionsEnabled'],
            'repoId': repo['id'], 'categories': repo['discussionCategories']['nodes'], 'topics': topics}


if __name__ == '__main__':
    data = export()
    with open(sys.argv[1] if len(sys.argv) > 1 else 'board.json', 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f"board: {len(data['topics'])} topics, {len(data['categories'])} categories, enabled: {data['enabled']}")
