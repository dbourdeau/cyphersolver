# AI work (Claude Opus 5.5), not checked by a person. audit_runs.py v1.0 5Dec2026 (lessons 1-5): list every tool call of
# the named subagent transcripts and flag any call that is not Read/Write/SubagentHandback or touches a path outside ALLOWED.
# Run: python -I -B -X utf8 audit_runs.py ALLOWED_DIR agentid...
import json, sys, re
D = "C:/Users/macmc/.claude/projects/C--Users-macmc-OneDrive---MCBRATNEY-LAW-PTY-LTD-CodeBreaking-27Nov2026/29b24497-61d6-445f-b6fc-10b6b859da96/subagents"
allowed = sys.argv[1].replace("/", "\\").lower().rstrip("\\")
bad = 0
for a in sys.argv[2:]:
    n = 0
    for line in open(f"{D}/agent-{a}.jsonl", encoding="utf-8"):
        try: o = json.loads(line)
        except Exception: continue
        c = (o.get("message") or {}).get("content")
        if not isinstance(c, list): continue
        for b in c:
            if b.get("type") != "tool_use": continue
            n += 1; nm = b["name"]; inp = b.get("input", {})
            p = str(inp.get("file_path", "")).replace("/", "\\").lower()
            ok = nm == "SubagentHandback" or (nm in ("Read", "Write") and p.startswith(allowed + "\\"))
            if not ok: bad += 1; print("FLAG", a, nm, json.dumps(inp)[:200])
    print(a, "tool calls", n)
print("AUDIT", "CLEAN" if bad == 0 else f"{bad} FLAGS")
