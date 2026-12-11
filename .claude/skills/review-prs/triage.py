#!/usr/bin/env python3
"""Snapshot every open PR and issue and sort them by who owes the next move.

Usage:  python .claude/skills/review-prs/triage.py <out-dir> [--pr N ...] [--issues-only] [--prs-only]

Writes <out-dir>/snapshot.json (full gh data), <out-dir>/triage.json (one row per item) and prints a
table. Read-only: it calls `gh` and touches nothing on GitHub.

Next move:
  us      the last word is the author's (a comment or a commit after our last comment), or nobody of
          ours has spoken yet
  author  our last comment is newer than anything from the author
  stale   waiting on the author for 4+ days (README Conventions, "Open items, and closing issues")
  other-maintainer  dbourdeau's own PR, last word his: it waits on bdudout's review (CODEOWNERS)
  standing          dbourdeau's own issue, last word his
"""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

MAINTAINERS = {"dbourdeau", "bdudout"}
OWNER = "dbourdeau"
REQUIRED = ("gate", "reading")
STALE_DAYS = 4
# Paths with no code owner (.github/CODEOWNERS, end): a maintainer may merge their own change to these.
DESIGN_ONLY = ("docs/style.css", "docs/site.js", "docs/home.js", "docs/herovid.js", "docs/zoom.js",
               "docs/cipher-reveal.js", "docs/solve-replay.js", "docs/atlas.js", "docs/archmap.js",
               "docs/apple-touch-icon.png")
PR_FIELDS = ("number,title,author,createdAt,updatedAt,isDraft,headRefName,headRefOid,baseRefName,"
             "isCrossRepository,headRepositoryOwner,mergeable,mergeStateStatus,reviewDecision,"
             "statusCheckRollup,reviewRequests,reviews,comments,commits,files,labels,url")
ISSUE_FIELDS = "number,title,author,createdAt,updatedAt,comments,labels,url"


def gh(args):
    out = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        sys.exit(f"gh {' '.join(args)} failed:\n{out.stderr}")
    return json.loads(out.stdout or "[]")


def ts(s):
    if not s or s.startswith("0001"):
        return None
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def login(obj):
    return ((obj or {}).get("login") or "").lower()


def is_bot(name):
    return name.endswith("[bot]") or name in {"github-actions", "dependabot"}


def design_only(path):
    return path in DESIGN_ONLY or path.startswith("docs/favicon") or (
        path.startswith("docs/pg-") and path.endswith(".css"))


def checks(rollup):
    res = {}
    for c in rollup or []:
        name = c.get("name") or c.get("context") or "?"
        state = (c.get("conclusion") or c.get("state") or c.get("status") or "").upper()
        if not state or state in {"IN_PROGRESS", "QUEUED", "PENDING", "EXPECTED"}:
            state = "PENDING"
        res[name] = state
    return res


def next_move(author, events, now):
    """events: list of (time, who). Returns (move, days_waiting, last_ours, last_theirs).

    The sessions running this skill post as dbourdeau, so "us" is dbourdeau. bdudout is the other
    maintainer: on his own threads he is the author like anyone else (the four-day rule applies to him
    too, but closing his threads is always asked first); on dbourdeau's threads he is the reviewer.
    """
    if author == OWNER:
        last = max(events)[1] if events else author
        if last == OWNER or not events:
            return "other-maintainer", 0, None, None
        return "us", 0, None, None
    ours = [t for t, w in events if w in MAINTAINERS and w != author]
    theirs = [t for t, w in events if w == author]
    last_ours = max(ours) if ours else None
    last_theirs = max(theirs) if theirs else None
    if last_ours and (not last_theirs or last_ours > last_theirs):
        days = (now - last_ours).total_seconds() / 86400
        return ("stale" if days >= STALE_DAYS else "author"), round(days, 1), last_ours, last_theirs
    return "us", 0, last_ours, last_theirs


def pr_row(p, now):
    author = login(p["author"])
    events = [(ts(c["createdAt"]), login(c["author"])) for c in p.get("comments", [])]
    events += [(ts(r.get("submittedAt")), login(r["author"])) for r in p.get("reviews", [])]
    for c in p.get("commits", []):
        who = {login(a) for a in c.get("authors", [])}
        events.append((ts(c.get("committedDate")), author if author in who else
                       next(iter(who & MAINTAINERS), next(iter(who), ""))))
    events = [(t, w) for t, w in events if t and not is_bot(w)]
    move, days, last_ours, last_theirs = next_move(author, events, now)
    chk = checks(p.get("statusCheckRollup"))
    paths = [f["path"] for f in p.get("files", [])]
    required = {k: chk.get(k, "MISSING") for k in REQUIRED}
    targets = sorted({x.split("/")[1] for x in paths if x.startswith("targets/") and x.count("/") >= 2})
    approvals = sorted({login(r["author"]) for r in p.get("reviews", []) if r.get("state") == "APPROVED"})
    if author == "dbourdeau":
        needs = "bdudout"
    elif author == "bdudout":
        needs = "dbourdeau"
    else:
        needs = "either maintainer"
    if paths and all(design_only(x) for x in paths):
        needs = "none (design only)"
    return {
        "kind": "pr", "number": p["number"], "title": p["title"], "author": author, "url": p["url"],
        "draft": p["isDraft"], "fork": p["isCrossRepository"], "head": p["headRefOid"][:10],
        "branch": p["headRefName"], "merge_state": p.get("mergeStateStatus"),
        "mergeable": p.get("mergeable"), "checks": chk, "required": required,
        "required_green": all(v == "SUCCESS" for v in required.values()),
        "ci_needs_approval": not chk and p["isCrossRepository"],
        "approvals": approvals, "approval_needed_from": needs,
        "files": len(paths), "only_targets": bool(paths) and all(x.startswith("targets/") for x in paths),
        "touches": sorted({x.split("/")[0] for x in paths}), "targets": targets,
        "next_move": move, "days_waiting": days,
        "last_ours": last_ours.isoformat() if last_ours else None,
        "last_author": last_theirs.isoformat() if last_theirs else None,
        "maintainer_thread": author in MAINTAINERS,
    }


def issue_row(i, now):
    author = login(i["author"])
    events = [(ts(c["createdAt"]), login(c["author"])) for c in i.get("comments", [])]
    events.append((ts(i["createdAt"]), author))
    events = [(t, w) for t, w in events if t and not is_bot(w)]
    move, days, last_ours, last_theirs = next_move(author, events, now)
    if author == OWNER and move == "other-maintainer":
        move = "standing"  # the owner's own issue (an invitation, a request) with the last word ours
    return {
        "kind": "issue", "number": i["number"], "title": i["title"], "author": author, "url": i["url"],
        "labels": [l["name"] for l in i.get("labels", [])], "comments": len(i.get("comments", [])),
        "next_move": move, "days_waiting": days,
        "last_ours": last_ours.isoformat() if last_ours else None,
        "last_author": last_theirs.isoformat() if last_theirs else None,
        "maintainer_thread": author in MAINTAINERS,
    }


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    only = [int(a) for a in argv[1:] if a.isdigit()]
    now = datetime.now(timezone.utc)
    prs = []
    if "--issues-only" not in argv:
        # One list call for the numbers, then one view per PR: a single list with comments, reviews and
        # commits exceeds GitHub's GraphQL node limit.
        numbers = only or [p["number"] for p in gh(
            ["pr", "list", "--state", "open", "--limit", "300", "--json", "number"])]
        prs = [gh(["pr", "view", str(n), "--json", PR_FIELDS]) for n in numbers]
    issues = [] if "--prs-only" in argv else gh(
        ["issue", "list", "--state", "open", "--limit", "300", "--json", ISSUE_FIELDS])
    if only:
        issues = [i for i in issues if i["number"] in only]
    (out / "snapshot.json").write_text(json.dumps({"taken": now.isoformat(), "prs": prs, "issues": issues},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
    rows = [pr_row(p, now) for p in prs] + [issue_row(i, now) for i in issues]
    order = {"us": 0, "stale": 1, "other-maintainer": 2, "author": 3, "standing": 4}
    rows.sort(key=lambda r: (order[r["next_move"]], r["kind"], r["number"]))
    (out / "triage.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"{len(prs)} open PRs, {len(issues)} open issues  ({now:%Y-%m-%d %H:%M} UTC)\n")
    for move in order:
        group = [r for r in rows if r["next_move"] == move]
        if not group:
            continue
        label = {"us": "OUR MOVE", "stale": f"STALE (author silent {STALE_DAYS}+ days after our comment)",
                 "other-maintainer": "DBOURDEAU'S OWN, WAITS ON BDUDOUT'S REVIEW",
                 "author": "WAITING ON AUTHOR",
                 "standing": "DBOURDEAU'S OWN ISSUES (last word his, no move)"}[move]
        print(f"== {label}: {len(group)}")
        for r in group:
            if move == "standing":
                print(f"  IS #{r['number']:<5} {r['title'][:110]}")
            elif r["kind"] == "pr":
                req = ",".join(f"{k}={v}" for k, v in r["required"].items())
                flags = [f for f, on in (("draft", r["draft"]), ("fork", r["fork"]),
                                         ("CI-needs-approval", r["ci_needs_approval"]),
                                         ("maintainer", r["maintainer_thread"])) if on]
                extra = f" waited {r['days_waiting']}d" if move in ("stale", "author") else ""
                print(f"  PR #{r['number']:<5} {r['author']:<14} {req:<34} {r['merge_state'] or '?':<9}"
                      f" {' '.join(flags)}{extra}\n         {r['title'][:110]}")
            else:
                extra = f" waited {r['days_waiting']}d" if move in ("stale", "author") else ""
                print(f"  IS #{r['number']:<5} {r['author']:<14} {r['comments']} comments{extra}"
                      f"\n         {r['title'][:110]}")
        print()
    print(f"wrote {out / 'snapshot.json'} and {out / 'triage.json'}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
