"""Speak script.py with Kokoro bm_george and write build/timing.json (line and word times).

    <venv with kokoro>/python tools/ljs51_film2/voice.py MODEL_DIR
MODEL_DIR holds kokoro-v1_0.pth, config.json and bm_george.pt (huggingface.co/hexgrad/Kokoro-82M, Apache-2.0).
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, soundfile as sf, torch
sys.path.insert(0, str(Path(__file__).parent))
from script import L, TAIL
HERE = Path(__file__).parent; VO = HERE / 'vo'; B = HERE / 'build'; VO.mkdir(exist_ok=True); B.mkdir(exist_ok=True)
SR = 24000; SPEED = .98; PAUSE = .42                    # PAUSE: extra silence after each sentence inside a line

def main(md):
    pipe = voice = None; t = 0; out = []
    for id_, gap, text, say in L:
        say = say or text
        h = hashlib.sha1(f'george|{SPEED}|{PAUSE}|{say}'.encode()).hexdigest()[:10]
        w, j = VO / f'{id_}_{h}.wav', VO / f'{id_}_{h}.json'
        if not (w.exists() and j.exists()):
            if pipe is None:
                from kokoro import KModel, KPipeline
                m = KModel(repo_id='hexgrad/Kokoro-82M', config=f'{md}/config.json', model=f'{md}/kokoro-v1_0.pth').eval()
                pipe = KPipeline(lang_code='b', repo_id='hexgrad/Kokoro-82M', model=m)
                voice = torch.load(f'{md}/bm_george.pt', weights_only=True)
            au, words, off = [], [], 0
            for r in pipe(say, voice=voice, speed=SPEED):
                a = r.audio.numpy()
                words += [[k.text, round(off + k.start_ts, 3), round(off + (k.end_ts or k.start_ts), 3)] for k in r.tokens if k.start_ts is not None]
                au.append(a); off += len(a) / SR
            a = np.concatenate(au); nz = np.nonzero(np.abs(a) > .004)[0]; s = max(0, nz[0] - 600); e = min(len(a), nz[-1] + 2400)
            a = a[s:e]; words = [[x, y - s / SR, z - s / SR] for x, y, z in words]
            for i in range(len(words) - 1, 0, -1):             # from the end, so earlier times stay valid
                if words[i - 1][0] in '.?;:' and any(c.isalnum() for c in words[i][0]):
                    lo, hi = int(words[i - 2][2] * SR) - 1200, int(words[i][1] * SR) + 600; en = np.convolve(np.abs(a[lo:hi]), np.ones(480) / 480, 'same'); c = lo + 240 + int(np.argmin(en[240:-240]))
                    a = np.concatenate([a[:c], np.zeros(int(PAUSE * SR), a.dtype), a[c:]]); words[i:] = [[x, y + PAUSE, z + PAUSE] for x, y, z in words[i:]]
            sf.write(w, a, SR); j.write_text(json.dumps(words))
        d = sf.info(w).duration; t += gap
        out.append(dict(id=id_, t=round(t, 3), d=round(d, 3), text=text, wav=w.name, words=json.loads(j.read_text())))
        t += d
    json.dump(dict(total=round(t + TAIL, 2), lines=out), open(B / 'timing.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    for o in out: print(f"{o['t']:7.2f} {o['d']:5.2f} {o['id']} {o['text'][:70]}")
    print('total', t + TAIL)
main(sys.argv[1])
