"""Give each DSWP recording its whale, time and order by matching click timing to the published tables.
Usage: python match_audio.py <wav dir> <data dir> <out.csv>
Every detected peak in a file is a candidate click; a table row fits when all its clicks land on peaks. Decoys (the same rows with
their intervals altered by 4-25 ms) measure how often a fit is chance."""
import sys, os, glob, numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, find_peaks
from scipy.ndimage import gaussian_filter1d
W, D, OUT = sys.argv[1:4]; rng = np.random.default_rng(0)
d = pd.read_csv(D+'/sperm-whale-dialogues.csv'); a = pd.read_csv(D+'/DominicaCodas.csv', encoding='utf-8-sig')
def rows(t, tab, mx): return [(tab, i, np.r_[0, np.cumsum(r[:n-1])]) for i, (n, r) in enumerate(zip(t.nClicks, t[['ICI%d' % k for k in range(1, mx)]].values)) if 4 <= n <= 10]
R = rows(d, 'dialogue', 10)+rows(a, 'labelled', 10)
DEC = []
for t, i, c in R: z = np.diff(c); DEC.append((t, i, np.r_[0, np.cumsum(np.maximum(.02, z+rng.choice([-1, 1], len(z))*rng.uniform(.004, .025, len(z))))]))
def one(p):
    try: fs, x = wavfile.read(p)
    except Exception: return None
    x = x.astype(float); x = x[:, np.argmax(x.std(0))] if x.ndim > 1 else x
    e = gaussian_filter1d(np.abs(sosfiltfilt(butter(4, [2000, 15000], 'band', fs=fs, output='sos'), x)), .0007*fs)
    pk, pr = find_peaks(e, height=max(3*np.median(e), .04*e.max()), distance=int(.012*fs)); h = pr['peak_heights']
    if len(pk) < 4: return None
    o = np.argsort(-h)[:60]; o.sort(); t = pk[o]/fs; h = h[o]; out = []
    for L in (R, DEC):
        best = []
        for tab, i, c in L:
            q = t[:, None]+c[None]; j = np.clip(np.searchsorted(t, q), 1, len(t)-1); j = np.where(np.abs(t[j-1]-q) < np.abs(t[j]-q), j-1, j); er = np.abs(t[j]-q); m = er.max(1); k = m.argmin()
            # clicks left unexplained that are as loud as the matched ones
            if m[k] < .004:
                used = set(j[k]); lo = np.median(h[j[k]]); ex = sum(1 for z in range(len(t)) if z not in used and h[z] > .6*lo and t[j[k][0]]-.01 < t[z] < t[j[k][-1]]+.01)
                best.append((m[k]+.002*ex, m[k], ex, tab, i, t[j[k][0]], len(c)))
        best.sort(); out.append(best[:3])
    return int(os.path.basename(p)[:-4]), fs, out
if __name__ == '__main__':
    fl = sorted(glob.glob(W+'/*.wav'), key=lambda p: int(os.path.basename(p)[:-4]))
    if len(sys.argv) > 4: fl = fl[::int(sys.argv[4])]
    with Pool(4) as po: Z = [z for z in po.map(one, fl, chunksize=4) if z]
    rec = []
    for f, fs, (re, de) in Z:
        for kind, b in (('real', re), ('decoy', de)):
            if b: rec.append(dict(file=f, fs=fs, kind=kind, err_ms=b[0][1]*1e3, extra=b[0][2], table=b[0][3], row=b[0][4], start=b[0][5], n=b[0][6], second_ms=(next((x[0] for x in b[1:] if x[3] == b[0][3]), 9))*1e3))
    r = pd.DataFrame(rec); r.to_csv(OUT, index=False)
    for th in (.2, .35, .5, .75, 1, 1.5, 2):
        q = r[(r.err_ms < th) & (r.extra == 0)]; print(th, q.groupby(['kind', 'table']).size().to_dict())
