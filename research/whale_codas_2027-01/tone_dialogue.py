"""Do whales answer each other's tone? DSWP audio placed in conversation order by click timing (match_audio.py found that the
120 kHz files are tag recording sw061b001, rows 0-220 of sperm-whale-dialogues.csv).
Usage: python tone_dialogue.py <wav dir> <data dir> <out.json>"""
import sys, os, glob, json, numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, find_peaks
from scipy.ndimage import gaussian_filter1d
W, D, OUT = sys.argv[1:4]; rng = np.random.default_rng(5)
d = pd.read_csv(D+'/sperm-whale-dialogues.csv'); d = d[d.REC.str.startswith('sw061b001')]; IC = [c for c in d if c.startswith('ICI')]
T = {i: np.r_[0, np.cumsum(r[IC].values[:r.nClicks-1].astype(float))] for i, r in d.iterrows() if r.nClicks >= 4}
DEC = {(i, k): np.r_[0, np.cumsum(np.maximum(.02, np.diff(c)+rng.choice([-1, 1], len(c)-1)*rng.uniform(.004, .025, len(c)-1)))] for i, c in T.items() for k in range(5)}
def one(p):
    fs, x = wavfile.read(p)
    if fs != 120000: return []
    x = x.astype(float); N = 4096; f = np.fft.rfftfreq(N, 1/fs); B = (f >= 2000) & (f <= 10000); w = int(.015*fs); out = []
    for ch in range(x.shape[1] if x.ndim > 1 else 1):
        y = x[:, ch] if x.ndim > 1 else x
        e = gaussian_filter1d(np.abs(sosfiltfilt(butter(4, [2000, 15000], 'band', fs=fs, output='sos'), y)), .0004*fs)
        pk, _ = find_peaks(e, height=max(2.5*np.median(e), .01*e.max()), distance=int(.006*fs)); t = pk/fs
        if len(t) < 4: continue
        for real, L in ((1, T), (0, DEC)):
            for i, c in L.items():
                q = t[:, None]+c[None]; j = np.clip(np.searchsorted(t, q), 1, len(t)-1); j = np.where(np.abs(t[j-1]-q) < np.abs(t[j]-q), j-1, j); er = np.abs(t[j]-q).max(1); k = er.argmin()
                if er[k] > .0005: continue
                r = dict(real=real, row=i if real else i[0], ch=ch, file=int(os.path.basename(p)[:-4]), err=er[k]*1e3, t0=t[k])
                if real:
                    def sp(s): z = y[max(0, s):s+w]; return np.abs(np.fft.rfft(z*np.hanning(len(z)), N))**2 if len(z) > w//2 else np.zeros(len(f))
                    g = [s for s in range(0, len(y)-w, w//2) if np.min(np.abs(t-(s+w/2)/fs)) > .012]; nz = np.median([sp(s) for s in g], axis=0) if len(g) > 3 else np.zeros(len(f))
                    P = np.array([sp(pk[a]-int(.003*fs)) for a in j[k]]); net = np.maximum(P-nz, .01*P); net = gaussian_filter1d(net, 250/(fs/N), axis=1)[:, B]; F = f[B]; cen = []; two = []
                    for s in net:
                        cen.append((s*F).sum()/s.sum()); v = 10*np.log10(s/s.max()); two.append(len(find_peaks(np.r_[-60, v, -60], prominence=4, height=-10)[0]) >= 2)
                    r.update(cent=np.log2(np.median(cen)), two=np.mean(two), level=10*np.log10(np.median(P[:, B].sum(1))), snr=10*np.log10(np.median(P[:, B].sum(1))/max(nz[B].sum(), 1e-9)))
                out.append(r)
    return out
if __name__ == '__main__':
    with Pool(4) as po: r = pd.DataFrame([z for q in po.map(one, sorted(glob.glob(W+'/*.wav')), chunksize=10) for z in q])
    O = dict(real_matches=int(r.real.sum()), decoy_matches=int((r.real == 0).sum()), decoys_per_row=5)
    m = r[(r.real == 1) & (r.snr > 6)].sort_values('err').drop_duplicates('row').set_index('row').join(d[['REC', 'Whale', 'TsTo', 'Duration', 'nClicks']]).sort_values('TsTo')
    O.update(codas=len(m), of_rows=len(T), median_err_ms=m.err.median(), per_whale=m.Whale.value_counts().to_dict())
    O['tone_by_whale'] = {int(w): dict(n=len(g), centre_hz=2**g.cent.median(), two_peak=g.two.mean()) for w, g in m.groupby('Whale') if len(g) > 4}
    # the two channels / tag placement make whales differ: work with each coda's tone relative to that whale's own mean
    m = m[m.groupby('Whale').cent.transform('size') > 4].copy()
    for v in ('cent', 'two', 'level'): m[v+'_r'] = m[v]-m.groupby('Whale')[v].transform('mean')
    for v in ('cent', 'two'): m[v+'_x'] = m[v]-m.groupby(['REC', 'Whale'])[v].transform('mean')   # and relative to this exchange
    ev = [(g.index.values, g) for _, g in m.groupby('REC') if len(g) > 1]
    def pairs(cross, gap=10):
        P = []
        for _, g in ev:
            w, t, ix = g.Whale.values, g.TsTo.values, g.index.values
            P += [(ix[i], ix[i+1]) for i in range(len(g)-1) if (w[i] != w[i+1]) == cross and t[i+1]-t[i] < gap]
        return P
    def test(P, v, n=5000):
        """correlation of tone across each pair; null: one whale's codas rotated against the other's within the exchange, so each keeps its own drift"""
        def c(s): a = np.array([[s[i], s[j]] for i, j in P]); return float(np.corrcoef(a[:, 0], a[:, 1])[0, 1])
        o = c(m[v].to_dict()); N = []
        gr = [g[v] for _, g in m.groupby(['REC', 'Whale'])]
        for _ in range(n):
            s = {}
            for g in gr: k = rng.integers(0, len(g)); s.update(zip(g.index, np.roll(g.values, k)))
            N.append(c(s))
        N = np.array(N); bs = [np.corrcoef(*np.array([[m[v][P[i][0]], m[v][P[i][1]]] for i in rng.integers(0, len(P), len(P))]).T)[0, 1] for _ in range(1000)]
        return dict(pairs=len(P), r=o, null_mean=N.mean(), null_95=np.quantile(N, .95), p=(1+(N >= o).sum())/(n+1), ci=np.nanquantile(bs, [.025, .975]).tolist())
    X, Y = pairs(True), pairs(False)
    for v in ('cent_r', 'two_r', 'level_r', 'cent_x', 'two_x'): O['reply_'+v] = test(X, v); O['own_previous_'+v] = test(Y, v)
    # could this sample have shown it? share of simulated samples of this size in which a true correlation b is detected (independent pairs, so optimistic)
    O['power_cent_x'] = {}
    for b in (.3, .5, .7):
        hit = 0
        for _ in range(200):
            a0 = rng.normal(size=len(X)); y = b*a0+np.sqrt(1-b*b)*rng.normal(size=len(X)); hit += np.corrcoef(a0, y)[0, 1] > 1.645/np.sqrt(len(X))
        O['power_cent_x'][b] = hit/200
    json.dump(O, open(OUT, 'w'), indent=1, default=float); m.drop(columns=['real']).to_csv(OUT.replace('.json', '.csv'), float_format='%.4f'); print(json.dumps(O, indent=1, default=float))
