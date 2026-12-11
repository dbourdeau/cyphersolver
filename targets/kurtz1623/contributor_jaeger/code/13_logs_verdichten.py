"""Verdichtet die Agentenprotokolle (stream-json): eingebettete Bilddaten (base64) werden durch einen Platzhalter mit
Länge und SHA-256 ersetzt, alles andere bleibt. Die Ausschnitte selbst sind aus bilder/ reproduzierbar.
Aufruf: python3 13_logs_verdichten.py [datei ...]   (ohne Argument: alle unter daten/agent_logs/, nur fertige Läufe)
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def walk(o):
    if isinstance(o, dict):
        if "base64" in o and isinstance(o["base64"], str) and len(o["base64"]) > 200:
            d = o["base64"]
            o = {**o, "base64": f"<entfernt: {len(d)} Zeichen, sha256 {hashlib.sha256(d.encode()).hexdigest()[:16]}>"}
        if o.get("type") == "base64" and isinstance(o.get("data"), str) and len(o["data"]) > 200:
            d = o["data"]
            return {**{k: v for k, v in o.items() if k != "data"},
                    "data": f"<entfernt: {len(d)} Zeichen base64, sha256 {hashlib.sha256(d.encode()).hexdigest()[:16]}>"}
        return {k: walk(v) for k, v in o.items()}
    if isinstance(o, list):
        return [walk(v) for v in o]
    return o


files = [pathlib.Path(a) for a in sys.argv[1:]] or sorted((ROOT / "daten" / "agent_logs").glob("*.jsonl"))
for f in files:
    vorher = f.stat().st_size
    out = []
    for line in f.read_text(errors="replace").splitlines():
        try:
            out.append(json.dumps(walk(json.loads(line)), ensure_ascii=False))
        except json.JSONDecodeError:
            out.append(line)
    f.write_text("\n".join(out) + "\n")
    print(f.name, vorher // 1024, "KB ->", f.stat().st_size // 1024, "KB")
