"""Tone of coda clicks, from audio (DSWP, huggingface.co/datasets/orrp/DSWP, CC BY 4.0).
Usage: python tone.py <wav dir> <DominicaCodas.csv> <out.json> [figure.png]"""
import sys, os, glob, json, struct, numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, find_peaks, resample_poly
from scipy.ndimage import gaussian_filter1d
FS = 44100; FLOOR = float(os.environ.get('FLOOR', 4)); rng = np.random.default_rng(3); F = np.fft.rfftfreq(2048, 1/FS); B = (F >= 2000) & (F <= 10000); FB = F[B]
from sklearn.neighbors import KNeighborsClassifier
A = pd.read_csv(sys.argv[2], encoding='utf-8-sig'); A = A[~A.CodaType.str.contains('NOISE')]
KN = {n: KNeighborsClassifier(min(7, len(t))).fit(t[['ICI%d' % k for k in range(1, n)]].values, t.CodaType) for n, t in A.groupby('nClicks')}
def one(p):
    """clicks of a file: time, level over noise, spectrum 2-10 kHz in dB (raw and with the file's own noise subtracted)"""
    try:
        if struct.unpack('<I', open(p, 'rb').read(8)[4:8])[0]+8 > os.path.getsize(p)+1: return p, 'truncated'
        fs, x = wavfile.read(p)
    except Exception as e: return p, repr(e)
    fmt = '%d/%d' % (fs, 1 if x.ndim == 1 else x.shape[1]); x = x.astype(float)
    if x.ndim > 1: x = x[:, np.argmax(x.std(0))]
    if fs != FS: x = resample_poly(x, FS//300, fs//300)
    e = np.abs(sosfiltfilt(butter(4, [2000, 15000], 'band', fs=FS, output='sos'), x)); e = gaussian_filter1d(e, .001*FS)
    # several loudness thresholds; keep the set of clicks whose timing is nearest a labelled coda (tone plays no part in the choice)
    nz = np.median(e); best = (9, None, None)
    for th in (.1, .15, .2, .25, .3, .4, .5, .6, .7):
        pk, _ = find_peaks(e, height=max(FLOOR*nz, th*e.max()), distance=int(.05*FS))
        if 3 <= len(pk) <= 10 and len(pk) in KN:
            z = np.diff(pk)/FS; di = KN[len(pk)].kneighbors([z])[0].mean()/np.sqrt(len(z))
            if di < best[0]: best = (di, pk, KN[len(pk)].predict([z])[0])
    di, pk, typ = best
    if pk is None: return p, 'no set of 3-10 clicks'
    if di > .03: return p, 'timing matches no known coda'
    def spec(c):
        a = c-int(.003*FS); s = x[max(0, a):a+int(.015*FS)]; s = s*np.hanning(len(s)); return np.abs(np.fft.rfft(s, 2048))**2
    q = [c for c in np.arange(700, len(x)-700, 661) if np.min(np.abs(pk-c)) > .03*FS]
    if len(q) < 5: return p, 'no noise window'
    N = np.median([spec(c) for c in q], axis=0)
    sm = lambda s: 10*np.log10(gaussian_filter1d(s, 250/(FS/2048))[B]+1e-9)
    P = np.array([spec(c) for c in pk]); raw = np.array([sm(s) for s in P]); net = np.array([sm(np.maximum(s-N, .01*s)) for s in P])
    snr = 10*np.log10(P[:, B].sum(1)/N[B].sum())
    return p, dict(t=pk/FS, raw=raw, net=net, snr=snr, fmt=fmt, type=typ)
def feats(s):
    s = s-s.max(); pk, pr = find_peaks(np.r_[-60, s, -60], prominence=4, height=-10); w = 10**(s/10)
    return FB[s.argmax()], (w*FB).sum()/w.sum(), min(len(pk), 3)
def icc(v, g):
    d = pd.DataFrame(dict(v=v, g=g)); k = d.groupby('g').v.transform('size').mean(); G = d.groupby('g').v; n = d.g.nunique()
    msb = (G.size()*(G.mean()-d.v.mean())**2).sum()/(n-1); msw = ((d.v-G.transform('mean'))**2).sum()/(len(d)-n); return (msb-msw)/(msb+(k-1)*msw)
def MI(a, b):
    c = pd.crosstab(a, b).values.astype(float); c /= c.sum(); e = c.sum(1, keepdims=True)@c.sum(0, keepdims=True); m = c > 0; return float((c[m]*np.log2(c[m]/e[m])).sum())
if __name__ == '__main__':
    fs = sorted(glob.glob(os.path.join(sys.argv[1], '*.wav')), key=lambda p: int(os.path.basename(p)[:-4]))
    with Pool(4) as po: R = po.map(one, fs, chunksize=20)
    bad = pd.Series([r if isinstance(r, str) else 'ok' for _, r in R]).value_counts().to_dict(); out = dict(files=len(fs), outcome=bad)
    row = []; prof = []
    for p, r in R:
        if isinstance(r, str) or np.median(r['snr']) < 10: continue
        for i in range(len(r['t'])):
            f = feats(r['net'][i]); row.append(dict(file=int(os.path.basename(p)[:-4]), fmt=r['fmt'], type=r['type'], i=i, n=len(r['t']), t=r['t'][i], snr=r['snr'][i], peak=f[0], cent=f[1], npk=f[2])); prof.append(r['net'][i]-r['net'][i].max())
    c = pd.DataFrame(row); prof = np.array(prof); out['codas_used'] = c.file.nunique(); out['clicks_used'] = len(c); out['formats'] = c.groupby('fmt').file.nunique().to_dict()
    out['click_peaks'] = c.npk.value_counts(normalize=True).sort_index().to_dict()
    for v in ('peak', 'cent', 'npk'):
        x = np.log(c[v]) if v != 'npk' else c[v].astype(float); w = x-x.groupby(c.fmt).transform('mean'); o = icc(w, c.file)
        nul = [icc(w.groupby(c.fmt).transform(lambda s: rng.permutation(s.values)), c.file) for _ in range(200)]
        out['same_tone_within_coda_'+v] = dict(icc=o, null_max=max(nul), p=(1+sum(z >= o for z in nul))/201)
        # stricter: clicks mixed only among 5 neighbouring files, which mostly share a recording
        bl = (c.file-1)//5; nul = [icc(x.groupby([bl, c.fmt]).transform(lambda s: rng.permutation(s.values)), c.file) for _ in range(200)]; o = icc(x, c.file)
        out['beyond_neighbouring_files_'+v] = dict(icc=o, null_mean=float(np.mean(nul)), null_max=max(nul), p=(1+sum(z >= o for z in nul))/201)
    # coda level
    g = c.groupby('file'); q = pd.DataFrame(dict(fmt=g.fmt.first(), n=g.n.first(), cent=g.cent.median(), peak=g.peak.median(), two=g.npk.apply(lambda s: (s >= 2).mean()), snr=g.snr.median(), dur=g.t.max()-g.t.min()))
    out['share_of_clicks_with_2+_peaks_per_coda'] = np.histogram(q.two, [0, .2, .4, .6, .8, 1.01])[0].tolist()
    c2 = (c.npk >= 2).groupby(c.fmt).transform(lambda s: rng.permutation(s.values)).groupby(c.file).mean(); out['  same_if_clicks_were_mixed'] = np.histogram(c2, [0, .2, .4, .6, .8, 1.01])[0].tolist()
    # rhythm label, then is tone free of rhythm?
    out['clicks_per_file'] = q.n.value_counts().sort_index().to_dict()
    q['type'] = c.groupby('file').type.first(); k = q.dropna().copy(); k = k[k.groupby('type').type.transform('size') >= 15]; out['codas_typed'] = len(k); out['types'] = k.type.value_counts().to_dict()
    k['tone'] = np.where(k.two >= .5, 'two', 'one'); o = MI(k.type, k.tone); nul = [MI(k.type, k.groupby('fmt').tone.transform(lambda s: rng.permutation(s.values))) for _ in range(500)]
    kb = (k.index-1)//15; nb = [MI(k.type, k.groupby(kb).tone.transform(lambda s: rng.permutation(s.values))) for _ in range(500)]
    sb = k.groupby(kb).snr.rank(pct=True) > .5; ns_ = [MI(k.type, k.groupby([kb, sb]).tone.transform(lambda s: rng.permutation(s.values))) for _ in range(500)]
    h = -sum(p*np.log2(p) for p in k.tone.value_counts(normalize=True)); out['tone_vs_rhythm'] = dict(H_tone=h, MI=o, null=float(np.mean(nul)), p=(1+sum(z >= o for z in nul))/501, null_same_session=float(np.mean(nb)), p_same_session=(1+sum(z >= o for z in nb))/501, null_same_session_and_loudness=float(np.mean(ns_)), p_same_session_and_loudness=(1+sum(z >= o for z in ns_))/501, two_share=(k.tone == 'two').groupby(k.type).mean().to_dict())
    # loudness check and glide
    out['two_peak_vs_snr_spearman'] = float(q.two.corr(q.snr, method='spearman'))
    sl = np.array([np.polyfit(s.i, np.log2(s.cent), 1)[0]*(len(s)-1) for _, s in c[c.n >= 4].groupby('file')]); ns = np.array([np.polyfit(rng.permutation(len(s)), np.log2(s.cent), 1)[0]*(len(s)-1) for _, s in c[c.n >= 4].groupby('file')])
    out['glide_octaves_over_coda'] = dict(median=np.median(sl), share_rising=(sl > 0).mean(), mean_abs=np.abs(sl).mean(), shuffled_mean_abs=np.abs(ns).mean(), n=len(sl), p=float(__import__('scipy.stats').stats.wilcoxon(np.abs(sl), np.abs(ns), alternative='greater')[1]))
    # is file order meaningful? neighbouring files alike means shared recording/whale
    z = q[['cent', 'two']].rank(); ix = q.index.to_series().diff() == 1; out['next_file_corr'] = {v: float(np.corrcoef(z[v][ix], z[v].shift()[ix])[0, 1]) for v in z}
    json.dump(out, open(sys.argv[3], 'w'), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
    if len(sys.argv) > 4:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        h = c.groupby('file').npk.transform(lambda s: (s >= 2).mean()); fig, ax = plt.subplots(1, 2, figsize=(11, 4))
        for m, l, col in ((h <= .2, 'mostly one-peak codas', '#2a78d6'), (h >= .8, 'mostly two-peak codas', '#c4501b')): ax[0].plot(FB/1000, np.median(prof[m.values], axis=0), label=l, color=col)
        ax[0].set(xlabel='kHz', ylabel='dB below click maximum', title='Median click spectrum'); ax[0].legend(frameon=False)
        b = np.arange(5); ax[1].bar(b-.2, out['share_of_clicks_with_2+_peaks_per_coda'], .4, color='#2a78d6', label='observed'); ax[1].bar(b+.2, out['  same_if_clicks_were_mixed'], .4, color='#b8b7b0', label='clicks mixed between codas')
        ax[1].set_xticks(b, ['0-20', '20-40', '40-60', '60-80', '80-100']); ax[1].set(xlabel='% of clicks in the coda with two or more peaks', ylabel='codas', title='Clicks in one coda share a tone'); ax[1].legend(frameon=False)
        for x in ax: x.spines[['top', 'right']].set_visible(False)
        fig.tight_layout(); fig.savefig(sys.argv[4], dpi=160)
