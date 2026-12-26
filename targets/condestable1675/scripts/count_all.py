"""Read share of the condestable1675 documents counted (22 Dec 2026, eighth Villahermosa round). One definition for every
counted letter (13 since 22 Dec 2026): the bare cipher letters (no decipherment of the time known), read by the counted key alone (key v9c: key v9, which passed
held-out C12, with 108 = S.M. and 109 = S.M.Cesárea, the barred f = i, 150 without a value, three blank signs and 68 = hol, 26 Dec 2026). Each reading is judged word by word by scripts/judge.py: a word is strict only where the key values of its
groups spell it; every other word and every unread stretch is one hole; a word broken at a line end counts once per half.
The letters with a translation of the time are read from those translations and are listed separately, not in this share.
Usage (from the target folder): python3 -I scripts/count_all.py"""
import subprocess, sys, re
KEY = 'verification/key_v9c.tsv'   # key v9 with 108 = S.M., 109 = S.M.Cesárea, sg_fbar = i, no value for 150, three blank signs and 68 = hol (26 Dec 2026)
DOCS = [('13 Sep 1673 (Mss/2408 f. 50r-v)', '0913'), ('19 Jun 1675 (Mss/2410 ff. 304r-307r)', '0619'),
        ('28 Aug 1675 (Mss/2410 ff. 169r-170r)', '0828'), ('20 Nov 1675 (Mss/2410 ff. 78r-80r)', '1120'),
        ('1672 (Mss/2409 no. 123)', '2409n123'), ('1 Feb 1673 (Mss/2409 no. 54)', '2409n054'),
        ('2 Jan 1675 (Mss/2409 no. 144)', '2409n144'), ('2 Jan 1675, duplicate (Mss/2409 no. 156)', '2409n156'),
        ('13 Feb 1675 (Mss/2414 no. 73)', '2414n073'), ('28 Feb 1675 (Mss/2414 no. 34)', '2414n034'),
        ('8 May 1675 (Mss/2414 no. 89)', '2414n089'), ('11 Sep 1675 (Mss/2410 no. 40)', '2410n040'),
        ('1676 (Mss/2411 f. 1r-v)', '2411f001')]
S = H = 0
print('document | strict words | holes | words | read share')
for label, d in DOCS:
    out = subprocess.run([sys.executable, '-I', 'scripts/judge.py', KEY, f'transcription/{d}_cipher_settled.tsv',
                          f'reading/{d}_reading_keyv9.md'], capture_output=True, text=True, check=True).stdout
    s, h = (int(x) for x in re.search(r'strict (\d+) holes (\d+)', out).groups())
    S += s; H += h
    print(f'{label} | {s} | {h} | {s + h} | {s / (s + h):.3f}')
print(f'total, read by key v9c alone | {S} | {H} | {S + H} | {S / (S + H):.3f}')
print('shown separately, read from translations of the time (not in the share): 11 Sep 1675, 9 Oct 1675, 25 Oct 1673 and its postscript, 9 May 1674')
