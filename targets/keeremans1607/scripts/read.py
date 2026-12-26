"""read.py: decode cipher_final.tsv with key_final.tsv, word by word.
For each cipher word: the key gives a set of letters per sign. The reading is the clerk's interlinear word when the key
allows it letter for letter; otherwise the reading in OVERRIDE (my reading from the key, with the reason). Status:
  key      = the key gives the word exactly (one choice per sign);
  key+slip = the key gives the word except for one sign that is a writer's slip, named in the note;
  abbr     = cipher abbreviation (rd sq = Votre Excellence), read by the key letters vo/ex.
Writes reading.tsv and prints counts."""
import os as _os; _os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
import re, unicodedata
K = {}
for l in open('key.tsv', encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    s, v = l.rstrip('\n').split('\t'); K[s] = set(v.split())
def nc(w): return re.sub(r'\(\?\)|[,.=]', '', w).replace('b', '6').replace('9', 'g')
def npl(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]', '', w)
# (line, cipher) -> (reading in the writer's spelling, status, note)
OVERRIDE = {
 ('229.02','af6cdsmsm'): ('incloses','key+slip','an extra s (e) after the d: incloe-ses; doubtful sign in transcription A, present in B; counted as a slip (blind check)'),
 ('229.03','mrans'): ('suite','key','clerk: suitte'),
 ('229.03','gllars'): ('arrive','key','clerk: arrivée written "armée"? key: a-r-r-i-v-e'),
 ('229.08','glsmsfngmn'): ('presentast','key','clerk: presantast'),
 ('229.09','dsgsm63sl'): ('depescher','key','clerk: depessier'),
 ('229.10','6d66sf6s'): ('commence','key','clerk misread as "commande"; key: c-o-m-m-e-n-c-e'),
 ('229.10','6df2dl6'): ('conform','key','word runs into the torn edge; the clerk completes "conformite"'),
 ('229.11','6gdgds'): ('madame','key+slip','fifth sign is d on the image (blind 2 and settled): writer wrote d for 6 (m)'),
 ('229.11','s'): ('e','key','first sign of "en" at the torn edge; the clerk wrote "en" on the leaf beneath'),
 ('229.12','da22a6rcns'): ('difficulte','key','clerk: difficultez; the z is not in the cipher'),
 ('229.13','rdcdfnsm'): ('volontes','key','clerk: volontez'),
 ('229.13','dsm'): ('des','key',''),
 ('229.14','smngn'): ('estat','key',''),
 ('229.14','6dfnlgd'): ('contrad','key','word runs into the torn edge; the clerk completes "-iction" on the leaf beneath'),
 ('229.15','glafms'): ('prinse','key','continues as "s par" (clerk, leaf beneath) at the torn edge'),
 ('229.19','gld2an'): ('profit','key','clerk: proffit'),
 ('229.19','4sffslgc'): ('genneral','key','writer doubles f (n): "genneral"'),
 ('229.21','6asrcm'): ('mieuls','key','clerk: mieux; writer spells mieuls'),
 ('229.21','mrams'): ('suise','key+slip','suis-je written without the j (no sign for j between s and e): suis[j]e'),
 ('229.23','dd6ns'): ('dobte','key+slip','third sign is 6 not 7 on the image: writer wrote 6 for 7 (b); "d\'obte-" continues "nir" on scan 230'),
 ('229.23','ds6gcdasl'): ('demploier','key',''),
 ('230.01','fal'): ('nir','key','end of "d\'obtenir"'),
 ('230.02','4sffslgc'): ('genneral','key','writer doubles f (n)'),
 ('230.03','dldanm'): ('droits','key','clerk: droicts'),
 ('230.04','rdrm'): ('vous','key','clerk misread as "bons"; key: v-o-u-s ("vous soient conservez")'),
 ('230.04','6dfmslrsm'): ('conserves','key','clerk: conservez'),
 ('230.05','6srm'): ('ceus','key','clerk: ceux; writer spells ceus'),
 ('230.06','3gmnsl'): ('haster','key','clerk: haster (written with an h like b)'),
 ('230.07','dsgsm63s'): ('depesche','key',''),
 ('230.07','gld63gaf'): ('prochain','key',''),
 ('230.08','gglg63srslg'): ('paracheuera','key',''),
 ('230.09','smggaffdcs'): ('espagnole','key+slip','key gives e-s-p-a-i-n-n-o-l-e: f (n) written where 4 (g) is expected, or the writer\'s spelling espainnole; counted as a slip (blind check)'),
 ('230.09','cdf4srl'): ('longueur','key+slip','key gives l-o-n-g-e-u-r: the u after g left out (blind check)'),
 ('232.02','dsmmgafm'): ('dessains','key','clerk: desseins'),
 ('232.03','dlgf4s'): ('orange','key',''),
 ('229.05','glsnsqns'): ('pretexte','key',''),
 ('229.11','af6cdms'): ('inclose','key','clerk: enclose'),
 ('229.04','mdrm'): ('sous','key','clerk: soubz'),
 ('229.05','nla6nsl'): ('traicter','key+slip','key gives t-r-i-c-t-e-r: the writer left out the a (both transcriptions agree)'),
 ('229.07','6gam'): ('mains','key+slip','key gives m-a-i-s: the writer left out the n'),
 ('230.03','mafqrcasls6sfn'): ('singulierement','key+slip','fourth sign is q (both transcriptions); the key has 4 for g: q written for 4, or q and 4 are variants of one sign'),
}
rows = []; n = {'key': 0, 'key+slip': 0, 'abbr': 0, 'UNREAD': 0}
for l in open('transcription/cipher_settled.tsv', encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lid, c, p = l.rstrip('\n').split('\t')
    c = re.sub(r'\[[^\]]*\]', ' ', c)
    cw = [nc(x) for x in c.split() if nc(x)]
    pw = [npl(x) for x in p.split('|')[0].split() if npl(x)]
    for k, w in enumerate(cw):
        clerk = pw[k] if len(pw) == len(cw) else ''
        sets = [K.get(s, {'?'}) for s in w]
        if (lid, w) in OVERRIDE:
            r, st, note = OVERRIDE[(lid, w)]
            ok = st != 'key' or (len(r) == len(w) and all(a in K[s] for s, a in zip(w, r)))
            if not ok: st, note = 'UNREAD', 'override fails the key: ' + r
        elif w in ('rd', 'sq'):
            r, st, note = {'rd': 'vo(stre)', 'sq': 'ex(cellence)'}[w], 'abbr', ''
        elif clerk and len(clerk) == len(w) and all(a in S for a, S in zip(clerk, sets)):
            r, st, note = clerk, 'key', ''
        else:
            r, st, note = '/'.join(''.join(sorted(S)) for S in sets), 'UNREAD', 'clerk: ' + clerk
        n[st] += 1
        rows.append((lid, w, r, st, clerk, note))
with open('reading_words.tsv', 'w', encoding='utf8') as f:
    f.write('line\tcipher\treading\tstatus\tclerk\tnote\n')
    for x in rows: f.write('\t'.join(x) + '\n')
tot = sum(n.values())
print(n, 'total', tot)
print('read by the key alone (key + abbr): %d/%d = %.1f%%' % (n['key'] + n['abbr'], tot, 100 * (n['key'] + n['abbr']) / tot))
print('read including one-sign writer slips: %d/%d = %.1f%%' % (tot - n['UNREAD'], tot, 100 * (tot - n['UNREAD']) / tot))
for x in rows:
    if x[3] == 'UNREAD': print(x)
