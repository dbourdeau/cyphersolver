"""Hilfsfunktion: Opus 5.5 über Claude Code (Abonnement, keine Zusatzkosten) mit Bilddateien befragen.

opus(prompt, bilder=[...], system=None, effort='high') -> Antworttext. Bilder werden über das Read-Werkzeug gelesen.
Rohantworten werden mit Zeitstempel unter daten/opus_roh/ abgelegt.
"""
import os, subprocess, time, pathlib, hashlib, json

BIN = os.environ.get("CLAUDE_SUBSCRIPTION_DIRECTSDK_COMMAND", "claude")
CFG = os.environ.get("CLAUDE_SUBSCRIPTION_DIRECTSDK_CONFIG_DIR")
ROOT = pathlib.Path(__file__).resolve().parent.parent
ROH = ROOT / "daten" / "opus_roh"; ROH.mkdir(parents=True, exist_ok=True)


def opus(prompt, bilder=(), system=None, effort="high", tries=3, tag="x"):
    p = prompt
    if bilder:
        p = "Lies zuerst mit dem Read-Werkzeug diese Bilddateien: " + ", ".join(str(b) for b in bilder) + "\n\n" + prompt
    cmd = [BIN, "-p", p, "--model", "claude-opus-5-5", "--allowedTools", "Read", "--no-session-persistence",
           "--setting-sources", "", "--output-format", "text", "--effort", effort]
    if system:
        cmd += ["--system-prompt", system]
    env = dict(os.environ)
    if CFG:
        env["CLAUDE_CONFIG_DIR"] = CFG
    for i in range(tries):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=900, env=env, cwd=str(ROOT))
            out = r.stdout.strip()
            if r.returncode == 0 and out:
                h = hashlib.sha1(p.encode()).hexdigest()[:10]
                (ROH / f"{tag}_{int(time.time())}_{h}.txt").write_text(json.dumps(
                    {"prompt": p, "system": system, "antwort": out}, ensure_ascii=False, indent=1))
                return out
        except subprocess.TimeoutExpired:
            pass
        time.sleep(5 * (i + 1))
    return ""
