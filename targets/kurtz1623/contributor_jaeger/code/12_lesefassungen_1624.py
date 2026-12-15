"""Startet die Lesefassungen (Prompt prompts/F_lesefassung.md) für die Briefe 1624 parallel als Opus-Agentenläufe.

Der Brief an Althan (16241008a) wird ausgenommen, weil er ein anderes Zeichensystem hat (code/10).
Aufruf: python3 12_lesefassungen_1624.py
"""
import subprocess, sys, pathlib
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRIEFE = ["16240318", "16240427", "16240525", "16240810", "16240903", "16241003a", "16241008"]
vorlage = (ROOT / "prompts" / "F_lesefassung.md").read_text()


def run(b):
    p = ROOT / "prompts" / f"F_{b}.md"
    p.write_text(vorlage.replace("{BRIEF}", b))
    r = subprocess.run([sys.executable, str(ROOT / "code" / "02_agent.py"), str(p), f"F_{b}", "--effort", "high"],
                       capture_output=True, text=True)
    ok = (ROOT / "daten" / f"lesefassung_{b}.md").exists()
    print(b, r.returncode, "ok" if ok else "FEHLT", flush=True)


with ThreadPoolExecutor(len(BRIEFE)) as ex:
    list(ex.map(run, BRIEFE))
