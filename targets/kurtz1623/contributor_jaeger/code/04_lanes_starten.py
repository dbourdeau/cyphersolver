"""Startet alle blinden Abschrift-Lanes parallel (je ein Opus-Agentenlauf) und wartet auf alle.

Aufruf: python3 04_lanes_starten.py <lanebasis> [lane ...]
"""
import subprocess, sys, pathlib, time
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
base = pathlib.Path(sys.argv[1])
names = sys.argv[2:] or sorted(p.name for p in base.iterdir() if p.is_dir())


def run(n):
    t = time.time()
    r = subprocess.run([sys.executable, str(ROOT / "code" / "02_agent.py"), str(base / n / "auftrag.md"), f"lane_{n}",
                        "--effort", "high", "--cwd", str(base / n)], capture_output=True, text=True)
    out = base / n / "abschrift.txt"
    msg = f"{n} rc={r.returncode} {int(time.time() - t)}s abschrift={'ja' if out.exists() else 'NEIN'} {r.stdout.strip()}"
    print(msg, flush=True)
    return msg


with ThreadPoolExecutor(len(names)) as ex:
    list(ex.map(run, names))
