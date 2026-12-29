# Letter-count test for telegram 80229 (catalogue 11651). Transposition keeps the letters, so the right plaintext
# should supply nearly all the letters of the ciphertext. Python standard library only. Run from the root of a clone
# of dbourdeau/cyphersolver: the controls are read from targets/polyak8026*/transcription*.txt.
# CC BY 4.0, minimumnz. Written by AI (Claude).
import re, glob, collections as C
L = lambda s: re.sub('[^a-z]', '', s.lower())
C80229 = L("""avcmu xlxah ontch vaaca lazod ujuaa uaipa skrut tupia ztjza ememn loljn smnej xilvp dmeah jnusa
iapaz isrcm ziesc aooao vxcld kladb nelup mjror ptroo pzalu oaiaz iooxt nbvey oskja uzuht oasbr
esnao stdpv bseaa jeonm bvkai tador iovea ciave xtaio zxcop xnota iishz dnpin hooem vlome nmipy
svaej aixrz enttz erdae ptjas adaip lrvyi rlieu edlvn""")
C80212 = L("""uksna dljpl ajdai skvne risla eadez steee hbevd metco uzldd rresc hdrso zhvoi meatl ryevs vsepd
neihz aenus ecnlm baava snzaz sdpso xktau eeevy alixr aldlk ntzji einmk paahd amlts joxab eoaxe arizt aucad
aonab acezr audou rivsa nvzsx aosyc outiy zxvuv sdane noxra austc aajsn cvils etacv dryha szlaa piatn arocz
eaeav yeeoj dozal riuni""")
FIRST = L("""koncom juna zaciatkom jula zajali sme dvadsatsedem zivych americkych letcov osmi sa zabili x
vlada zachovava presne predpisy zenevskej konvencie a vydala ihned podriadenym uradom obeznik
ze treba ludsky zachadzat a chranit pred pripadnym nasilim zvedavostou a ze odplata je zakazana
aby sa nestaly pripady ako juzneho suseda x nas cerveny kriz sa usilovne stara x""")
SECOND = L("""zajatci v listoch rodinam vychvaluju zaobchadzanie x burzio prejavil napadny zaujem o zajatcov x
ukazal som mu listy a vcera zaviedol na dvojhodinovu navstevu tabora x mal najlepsi dojem lebo
zajatci mu priamo prejavili uplne uspokojenie s nasim postupom x iste poda zpravu vatikanu
spomente aj vy prilezitostne dobre zaobchadzanie""")
def uncovered(cipher, plain):
    "letters of the ciphertext that the plaintext does not supply"
    return sum((C.Counter(cipher) - C.Counter(plain)).values())
print('80229', len(C80229), 'letters. Not supplied by the second half of the draft:', uncovered(C80229, SECOND),
      '| by the first half:', uncovered(C80229, FIRST))
print('80212', len(C80212), 'letters. Not supplied by the first half:', uncovered(C80212, FIRST),
      '| by the second half:', uncovered(C80212, SECOND))
print('Controls: other telegrams of the office, every stretch of 285 letters (step 5; shorter ones whole), against the second half')
files = [(f, ''.join(re.findall(r'\b[a-z]{5}\b', ''.join(l for l in open(f, encoding='utf8') if not l.lstrip().startswith('#')).lower())))
         for f in sorted(glob.glob('targets/polyak8026*/transcription*.txt'))]
low = []
for name, t in files + [('80212', C80212)]:
    if len(t) < 270: continue
    w = [uncovered(t[i:i + 285], SECOND) for i in range(0, max(1, len(t) - 284), 5)]
    low.append(min(w)); print(f'  {name}: {len(t)} letters, {len(w)} stretches, lowest {min(w)}')
print('Lowest control:', min(low))
