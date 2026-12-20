"""apply_dec2026.py: write dec2026/<rec>_reading.txt from the dudout readings, replacing only the listed code-group holes
by the key values entered in key_codes.tsv on 20 Dec 2026 (from R9614 aligned with R9613's contemporary decipherment,
R9621's decipherment, and the nomenclator's alphabetical slot; see dec2026/README.md). Each replacement is listed here
(file, line, token as in the dudout reading, replacement); nothing else in the readings changes."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H)
R = {
 'R9607': ('dudout/R9607_reading.md', [
   ('65r.03','<ni>','mucho'), ('65r.04','<tal>','fin'), ('65r.11','<voc>s','dichas'), ('65r.15','<ci>','doze'),
   ('65r.28','<xam>','defension'), ('65v.16','<hod>','Rey·de·Inglaterra'), ('66v.11','<hac>','quiere'),
   ('66v.12','<ref>','Italia'), ('67r.04','<voc>','dicha'), ('67r.20','<pod>','manera'),
   # tac = escrive, entered later on 20 Dec 2026 from R9651's clear copy of R9655's sentence; only the two places 'me <tac> Prospero'
   ('65v.23','<tac>','escrive'), ('66v.06','<tac>','escrive')]),
 'R9610': ('dudout/R9610_reading.md', [
   ('133r.19','<ci>','doze'), ('133v.22','<pod>','manera')]),
 'R9640': ('dudout/R9640_reading.txt', [
   ('139r.09','<hod>','Rey·de·Inglaterra'), ('139r.12','<pod>','manera'), ('139r.20','<hod>','Rey·de·Inglaterra'),
   ('139v.06','<pod>','manera'), ('139v.18','<mif>','{Papa}'), ('139v.21','<mif>','{Papa}'), ('139v.22','<mif>','{Papa}'),
   ('140r.01','<hod>','Rey·de·Inglaterra'), ('140r.06','<hod>','Rey·de·Inglaterra'), ('140r.11','<ref>','Italia'),
   ('140r.18','<xec do>','consultado'), ('140v.01','<xec> do','consultado'), ('140v.04','<xec> do','consultado'),
   ('140v.07','<xec> do','consultado'), ('141r.11','<hod>','Rey·de·Inglaterra'), ('141r.19','<yog>','cardenal')]),
 'R9647': ('dudout/R9647_reading.txt', [
   ('257r.09','<hod>','Rey·de·Inglaterra'), ('257r.11','<ref>','Italia'), ('257r.12','<pod>','manera'),
   ('257r.13','<ni>','mucho'), ('257r.15','<hac>','quiere'), ('257r.23','<reg-mente>','juntamente'),
   ('257r.30','<nid-ciones>','negociaciones'), ('257v.01','<hod>','Rey·de·Inglaterra'), ('257v.08','<ref>','Italia'),
   ('257v.11','<hod>','Rey·de·Inglaterra'), ('258r.01','<hod>','Rey·de·Inglaterra'), ('258r.13','<nid-cion>','negociacion'),
   ('258r.21','<mif>','{Papa}'), ('258r.23','<nid-cion>','negociacion'), ('258v.07','<mif>','{Papa}'),
   ('258v.21','<mif>','{Papa}'), ('258v.22','<mif>','{Papa}'), ('258v.24','<mif>','{Papa}')]),
}
for rec, (src, subs) in R.items():
    lines = open(os.path.join(T, src), encoding='utf-8').read().split('\n'); done = 0
    for ref, old, new in subs:
        for i, l in enumerate(lines):
            if l.startswith(ref + ' ') and old in l:
                lines[i] = l.replace(old, new, 1); done += 1; break
        else: sys.exit(f'{rec} {ref} {old}: not found')
    hdr = (f'# {rec} reading, December 2026 re-tag (dec2026/apply_dec2026.py) of {src}: {done} code-group holes replaced by key values\n'
           f'# entered 20 Dec 2026 (key_codes.tsv, "[dec2026: ...]"). Rey·de·Inglaterra is one code (hod), counted as one word; mif = Papa? (sense and slot only) is braced {{Papa}}, probable.\n'
           f'# Nothing else changed; markup as in the source file (plain = S, {{w}} = P, <w> = I, [w] = R).\n')
    open(os.path.join(H, rec + '_reading.txt'), 'w', encoding='utf-8').write(hdr + '\n'.join(lines))
    print(rec, done)
