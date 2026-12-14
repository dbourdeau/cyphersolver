"""batch.py: second-pass tools for one first-pass blind batch of gerlach1252 (generalised from the batch L scripts).

Usage: python3 -I batch.py <BATCH> <command>
  doubts     -> W/doubts_<B>.tsv           every doubt-marked sign with its word and the reader's note
  fetch      -> W/img/full<scan>.jpg      full-size Wellcome IIIF images of the batch's scans (plain GET, logged)
  lines      -> print per page: scan, BLIND line count, detected line count, lines to look at
  apply      -> W/BLIND_<B>_pass2.tsv      the frozen BLIND.tsv with W/IMAGE_CHECK_<B>.tsv applied
  reconcile  -> W/reconcile_<B>.tsv        first-pass marked words against the pass-2 decode
W = /home/claude/fr_gerlach/<B>2 ; first-pass batch files read-only from /home/claude/gerlach_next/<B>/
"""
import os, re, sys, subprocess, time, hashlib, collections
B, cmd = sys.argv[1], sys.argv[2]
G = f"/home/claude/gerlach_next/{B}"
W = f"/home/claude/fr_gerlach/{B}2"
os.makedirs(W, exist_ok=True)
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def blind_rows():
    rows = [l.rstrip("\n").split("\t") for l in open(f"{G}/BLIND.tsv", encoding="utf-8")]
    body = [r + [""] * (5 - len(r)) for r in rows[1:] if any(x.strip() for x in r)]
    seen, last = set(), None   # a page label that comes back after another page (O: two pages 175) gets 'b'
    for r in body:
        if r[0] != last:
            last = r[0]; lab = r[0] + "b" if r[0] in seen else r[0]; seen.add(r[0]); cur = lab
        r[0] = cur
    return rows[0], body


def pages_scans():
    fz = open(f"{G}/FREEZE.txt").read()
    a, b = re.search(r"scans (\d{4})-(\d{4})", fz).groups()
    scans = [f"{i:04d}" for i in range(int(a), int(b) + 1)]
    pages = []
    for r in blind_rows()[1]:
        if r[0] not in pages:
            pages.append(r[0])
    return pages, scans


if cmd == "doubts":
    out = []
    for r in blind_rows()[1]:
        words = r[2].split(" , ")
        for wi, w in enumerate(words):
            for ti, t in enumerate(w.split()):
                if re.match(r"^[A-Z0-9]+\?$", t):
                    out.append("\t".join([r[0], r[1], f"w{wi+1}", f"s{ti+1}", t, w.strip(), r[4]]))
    open(f"{W}/doubts_{B}.tsv", "w").write("page\tline\tword_no\tsign_no\ttoken\tword_signs\treader_note\n" + "\n".join(out) + "\n")
    print(len(out), "doubt-marked signs")

elif cmd == "fetch":
    os.makedirs(f"{W}/img", exist_ok=True)
    pages, scans = pages_scans()
    log = open(f"{W}/img/FETCH_LOG.txt", "a")
    for s in scans:
        dst = f"{W}/img/full{s}.jpg"
        if os.path.exists(dst):
            continue
        u = f"https://iiif.wellcomecollection.org/image/b19695561_{s}.jp2/full/full/0/default.jpg"
        code = subprocess.run(["curl", "-s", "-o", dst, "-w", "%{http_code}", u], capture_output=True, text=True).stdout
        md5 = hashlib.md5(open(dst, "rb").read()).hexdigest()
        log.write(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} GET {u} http={code} md5={md5} bytes={os.path.getsize(dst)}\n")
        time.sleep(2)
    log.close()
    print(open(f"{W}/img/FETCH_LOG.txt").read())

elif cmd == "lines":
    pages, scans = pages_scans()
    J = [l.rstrip("\n").split("\t") for l in open(f"{G}/judge/judge.tsv", encoding="utf-8")][1:]
    bad = collections.defaultdict(set)
    for r in J:
        try:
            if int(r[4]) + int(r[5]) > 0:
                bad[r[0].replace("p.", "")].add(r[1])
        except (ValueError, IndexError):
            pass
    D = [l.split("\t") for l in open(f"{W}/doubts_{B}.tsv").readlines()[1:]]
    for d in D:
        bad[d[0]].add(d[1])
    n = collections.Counter(r[0] for r in blind_rows()[1])
    for p, s in zip(pages, scans):
        ls = sorted(bad[p])
        print(p, s, n[p], ",".join(x for x in ls))

elif cmd == "apply":
    R = [l.rstrip("\n").split("\t") for l in open(f"{W}/IMAGE_CHECK_{B}.tsv") if l.strip()][1:]
    hdr, body = blind_rows()
    idx = {(r[0], r[1]): i for i, r in enumerate(body)}
    plan = {}
    for p, l, old, occ, new, cls, note in R:
        i = idx[(p, l)]; toks = body[i][2].split()
        pos = [k for k, t in enumerate(toks) if t == old]
        assert len(pos) >= int(occ), (p, l, old, occ, toks)
        plan.setdefault(i, []).append((pos[int(occ) - 1], new, old))
    n = 0
    for i, ch in plan.items():
        toks = body[i][2].split()
        for k, new, old in sorted(ch, reverse=True):
            assert toks[k] == old
            if new != old:
                toks[k:k + 1] = new.split(); n += 1
        body[i][2] = " ".join(toks)
    open(f"{W}/BLIND_{B}_pass2.tsv", "w").write("\n".join("\t".join(r[:5]) for r in [hdr] + body) + "\n")
    print("rows", len(R), "token edits", n, collections.Counter(r[5] for r in R))

elif cmd == "reconcile":
    def norm(s):
        return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
    dec = {}
    for l in open(os.environ.get("DEC", f"{W}/{B}_pass2_v31.tsv"), encoding="utf-8").read().split("\n")[1:]:
        f = l.split("\t")
        if len(f) >= 3 and f[1][1:].isdigit():
            dec[(f[0], int(f[1][1:]))] = norm(f[2])
    txt = open(f"{G}/reading.md", encoding="utf-8").read()
    rows = []
    for sec in re.split(r"^## p\.? ?", txt, flags=re.M)[1:]:
        head = sec.split("\n", 1)[0].strip()
        page = head.split()[0] + ("b" if "second" in head else "")
        notes = {}
        for m in re.finditer(r"^(\d+)\. (.*)$", sec, re.M):
            notes[m.group(1)] = m.group(2)
        for m in re.finditer(r"^`([0-9a]+(?:/2)?)\.(\d+)` (.*?)\s*$", sec, re.M):
            ln = int(m.group(2))
            for w in m.group(3).split():
                mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w)
                if not mm:
                    continue
                word, n = mm.group(1), mm.group(2).translate(SUP)
                note = notes.get(n, "")
                if word.startswith("⟨"):
                    kind, target = "corrected", word.strip("⟨⟩")
                elif "[?]" in word:
                    kind, target = "nosense", ""
                else:
                    kind = "left"
                    t = re.search(r"sense probably \*([^*]+)\*", note)
                    target = t.group(1) if t else ""
                d = re.search(r"decoded \*([^*]+)\*", note) or re.search(r"^[0-9a/]+\.\d+ \*([^*]+)\*", note)
                decoded = d.group(1) if d else ""
                here = dec.get((page, ln), "") + dec.get((page, ln + 1), "")
                ok = bool(target) and norm(target) in here and (not decoded or norm(decoded) not in here or norm(decoded) in norm(target))
                rows.append((page, ln, word, kind, decoded, target, "resolved" if ok else "open", note))
    with open(os.environ.get("RECOUT", f"{W}/reconcile_{B}.tsv"), "w", encoding="utf-8") as f:
        f.write("page\tline\tword_in_pass1\tkind\tdecoded_pass1\ttarget\tpass2\tnote\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    print(len(rows), "marked words;", sum(r[6] == "resolved" for r in rows), "resolved")
