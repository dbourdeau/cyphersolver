"""parse.py: read-only parse of each batch's frozen pass-2 body into word tokens with read/hole status, paired with the
first-pass reading token at the same position; checks the totals against the frozen count file."""
import re, json, sys, collections
G = '/home/claude/gsp'
BODY = {b: f"{G}/{b}/reading_{b}_pass2_body.md" for b in "DEFGHJMI"}
BODY['I'] = f"{G}/I/reading_I_pass2_body_corr.md"
CNT = {b: f"{G}/{b}/count_{b}_pass2.md" for b in "DEFGHJMI"}
CNT['I'] = f"{G}/I/count_I_pass2_corr.md"
REF = {b: (f"{G}/{b}/ref/reading.md" if b in "DGHM" else f"{G}/{b}/first_pass/reading.md") for b in "DEFGHJMI"}
TOK = re.compile(r"<[^>]*>\S*|\S+")
def strip_extra(s):
    s = re.sub(r"\{[^}]*\}", " ", s); s = re.sub(r"\[illustration[^\]]*\]", " ", s)
    s = re.sub(r"\[(?!\?\])[^\]]*\]", " ", s)
    s = s.replace("(end mark)", " ").replace("(word continued above)", " ")
    s = re.sub(r"(^|\s)[⁰¹²³⁴⁵⁶⁷⁸⁹]+(?=\s|$)", " ", s)
    s = s.replace("⟨zu ", "⟨zu~")
    return s
def lines(path):
    out = collections.OrderedDict(); page = None
    for l in open(path, encoding="utf-8"):
        m = re.match(r"^## p\.\s*(\d+)", l)
        if m: page = m.group(1); continue
        m = re.match(r"^`?(\d+)\.(\d+)`?\s+(.*?)\s*$", l)
        if m and page and m.group(1) == page:
            out[(page, int(m.group(2)))] = m.group(3)
    return out
def status(t):
    if t.startswith("<") or t.endswith("?") or "[?]" in t or t.endswith("!"): return "hole"
    return "read"
def batch(b):
    body, ref = lines(BODY[b]), lines(REF[b])
    rows = []
    for (p, ln), txt in body.items():
        bt = TOK.findall(strip_extra(txt)); rt = TOK.findall(strip_extra(ref.get((p, ln), "")))
        zi = [i for i, t in enumerate(rt) if t.startswith("⟨zu~")]
        for i in reversed(zi):
            if len(bt) == len(rt) + 1 and not bt[i].startswith("<"): bt[i:i+2] = [bt[i] + "~" + bt[i+1]]
        if len(rt) == len(bt) + 1:
            j = next((k for k, t in enumerate(rt) if t in ("[?]", "#") or re.fullmatch(r"\[\?\][⁰¹²³⁴⁵⁶⁷⁸⁹]*", t)), None)
            if j is not None: rt = rt[:j] + rt[j+1:]
        for i, t in enumerate(bt):
            rows.append(dict(batch=b, page=p, line=ln, i=i, tok=t, st=status(t), ref=rt[i] if i < len(rt) and len(rt) == len(bt) else "", refline=" ".join(rt), n_body=len(bt), n_ref=len(rt)))
    return rows, body, ref
def frozen(b):
    t = open(CNT[b], encoding="utf-8").read()
    m = re.search(r"\| All \| (\d+) \| (\d+) \| \d+ - \d+ = (\d+) \|", t); return tuple(int(x) for x in m.groups())
if __name__ == "__main__":
    for b in "DEFGHJMI":
        rows, body, ref = batch(b); w = len(rows); r = sum(x['st'] == 'read' for x in rows)
        mis = sorted({(x['page'], x['line'], x['n_body'], x['n_ref']) for x in rows if x['n_body'] != x['n_ref']})
        print(b, "body words", w, "read", r, "frozen", frozen(b), "lines w/ token-count mismatch", len(mis), mis[:6])
