"""Join the rendered parts, add the sound, write captions and poster into docs/: python finish.py [captions]"""
import json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; B = HERE / 'build'; DOCS = HERE.parents[1] / 'docs'; NAME = 'ljs51casebook'; run = lambda *a: subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
TM = json.load(open(B / 'timing.json', encoding='utf8'))
def halves(s):                                                # cut a long sentence near its middle, at a comma if one is close
    if len(s) <= 84: return [s]
    c = min((m.start() for m in re.finditer(' ', s)), key=lambda i: abs(i - len(s) / 2) - (18 if s[i - 1] in ',;' else 0)); return halves(s[:c]) + halves(s[c + 1:])
def captions():
    st = lambda t: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{t % 60:06.3f}'; out = []
    for l in TM['lines']:
        chunks = []                                            # sentences, joined while short, split at commas while long
        for s in re.split(r'(?<=[.!?:;])\s+', l['text']):
            if chunks and len(chunks[-1]) + len(s) < 62: chunks[-1] += ' ' + s
            else: chunks += halves(s)
        sp = [w for w in l['words'] if re.search(r'\w', w[0])]; n = len(l['text'].split()); i = 0; ts = []
        for c in chunks: ts.append(max(0, sp[min(len(sp) - 1, round(i * len(sp) / n))][1])); i += len(c.split())
        ts.append(l['d'] + .25)
        for c, a, b in zip(chunks, ts, ts[1:]): out.append([l['t'] + a, l['t'] + b, c])
    for a, b in zip(out, out[1:]): a[1] = min(max(a[1], a[0] + 1.0), b[0] - .02)
    (DOCS / f'{NAME}.vtt').write_text('WEBVTT\n\n' + '\n\n'.join(f'{st(a)} --> {st(b)}\n{c}' for a, b, c in out) + '\n', encoding='utf8', newline='\n'); return out
if __name__ == '__main__':
    for c in captions(): print(f'{c[0]:7.2f} {c[1] - c[0]:5.2f} {len(c[2]):3d} {c[2]}')
    if 'captions' not in sys.argv:
        run('-f', 'concat', '-i', B / 'parts.txt', '-i', B / 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '27', '-maxrate', '1500k', '-bufsize', '5M', '-pix_fmt', 'yuv420p', '-g', '60', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', DOCS / f'{NAME}.mp4')
        run('-ss', json.load(open(B / 'cues.json'))['marks']['title'] + 3.3, '-i', DOCS / f'{NAME}.mp4', '-frames:v', '1', '-vf', 'scale=1280:-2', '-q:v', '3', DOCS / f'{NAME}-poster.jpg')
        print((DOCS / f'{NAME}.mp4').stat().st_size / 1e6, 'MB')
