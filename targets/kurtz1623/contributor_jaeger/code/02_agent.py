"""Startet einen Opus-5.5-Agentenlauf (Claude Code, Abonnement) mit Lese-, Schreib- und Bash-Zugriff im Auftragsordner.

Aufruf: python3 02_agent.py <promptdatei> <logname> [--effort high]
Der Agent darf mit python3/PIL Ausschnitte aus bilder/ erzeugen (nur unter crops/), Ergebnisse schreibt er laut Prompt
unter daten/. Rohausgabe (stream-json) landet in daten/agent_logs/<logname>.jsonl.
"""
import os, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
prompt = pathlib.Path(sys.argv[1]).read_text()
log = ROOT / "daten" / "agent_logs"; log.mkdir(parents=True, exist_ok=True)
effort = sys.argv[sys.argv.index("--effort") + 1] if "--effort" in sys.argv else "high"
env = dict(os.environ)
env["CLAUDE_CONFIG_DIR"] = os.environ["CLAUDE_SUBSCRIPTION_DIRECTSDK_CONFIG_DIR"]
cmd = [os.environ["CLAUDE_SUBSCRIPTION_DIRECTSDK_COMMAND"], "-p", prompt, "--model", "claude-opus-5-5",
       "--allowedTools", "Read", "Write", "Edit", "Bash", "Glob", "Grep", "--no-session-persistence", "--setting-sources", "",
       "--output-format", "stream-json", "--verbose", "--effort", effort, "--permission-mode", "acceptEdits"]
cwd = sys.argv[sys.argv.index("--cwd") + 1] if "--cwd" in sys.argv else str(ROOT)
with open(log / f"{sys.argv[2]}.jsonl", "w") as f:
    r = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, env=env, cwd=cwd)
print("exit", r.returncode)
