"""Strict read count by words (README Conventions: read bar, sure words only, cipher words only; 20 Dec 2026).

    python measure_words.py            per-letter and total figures
    python measure_words.py --list     every cipher row with its class

Unit: a plain word written in cipher. A cipher group that spells several plain words ("DIUOI" = di voi) counts each;
a word split over two groups or two lines ("PRO / CESSO") counts once, on the group that ends it. Clear words are out
of both numerator and denominator. Code numerals (kind N) are cipher words: 12 (glossed "Zanobi" in LXXII 170) is
read; every other numeral is a hole, 10 included (its gloss reads "Duca" plus an illegible word: which duke, and
whether the code is one word or two, is not known; Maintainer decisions, 20 Dec 2026).

A word is read only when the key file (key_refined.tsv, through decode.py) spells it for the signs as transcribed,
with nothing supplied or corrected. Spelling of the writer (single for double consonants, cuesta, pionbata, pubricare,
ghoverno, gaglardo, Lucesi, trauuestiti, ce for che as glossed in LXXII 170 18/1), the barred p for per, and elisions (l'occhio, gl'ò, egl'è, v'avisai) are
spelling conventions, not marked. A word that needs one letter changed (ndn for non, chiest, erdino,
sacino for facino, Palago, Gunta), letters supplied (pigl[ia]re, [in]dustria, dett[o]mi) or a stray letter
dropped (cavare[d]) is a hole. measure.py (6 Nov 2026) counted groups and let doubtful words count as read; this file
replaces it as the strict figure.
"""
import csv, sys
import contextlib, io
import decode
with contextlib.redirect_stdout(io.StringIO()):
    from measure import UNREAD  # measure.py prints its own figures on import

# (read words, hole words) for rows whose default is wrong. Default: a row in measure.py UNREAD = (0, 1); any other
# cipher row = (1, 0); a numeral = (0, 1), except 12.
OVERRIDE = {
    't252.tsv': {
        '1.3': (2, 0),   # p[er] avisarvi
        '1.8': (2, 0),   # à mandato
        '2.5': (2, 0),   # e comandasgli
        '4.9': (2, 0),   # una lettra
        '5.11': (2, 0),  # e paura
        '6.2': (2, 0),   # di llui
        '6.5': (2, 1),   # NDN si partiva: 'ndn' for non (o = d where r = o is wanted) is a hole
        '7.3': (2, 0),   # è arabiato
        '7.9': (0, 1),   # SACINO: 'facino' wants f where the key gives s
        '8.1': (0, 1),   # PIGL + RE (8.2): pigl[ia]re, letters supplied
        '8.2': (0, 0),
        '8.4': (1, 1),   # del | Palago (Palagio wants an i)
        '8.5': (2, 0),   # e Pagolo
        '9.1': (1, 1),   # di | Gunta (Giunta wants an i)
        '9.2': (2, 0),   # e mettere
        '9.3': (2, 0),   # in caste|lo (9.4) = in Castello
        '9.4': (0, 0),
        '10.7': (2, 0),  # à domandato (word-final o = o, key row o$)
        '11.1': (2, 0),  # non si
        '11.2': (0, 1),  # PARTT: partì wants i for the second t
        '11.9': (0, 1),  # AUDIATE: not a word (abbiate? aiutate?)
        '12.8': (2, 0),  # in fretta
        '13.2': (2, 0),  # a voi
    },
    't142.tsv': {
        '3.5': (2, 0),   # e privilegi
        '3.6': (2, 0),   # ce (che, the writer's spelling: LXXII 170 18/1 glosses {sg} x as che) | la
        '3.7': (0, 1),   # CHIEST: Chiesa wants a for the final t
        '4.4': (2, 0),   # dal duca
        '4.6': (0, 1),   # INUINO: infino wants f
        '4.7': (2, 0),   # a cuesto
        '5.8': (1, 0),   # O: ò (non ò potuto), word-final o = o
        '10.9': (1, 0),  # NO: no (non), word-final o = o
        '5.9': (1, 0),   # potu|to (5.10) = potuto
        '5.10': (0, 0),
        '5.14': (0, 0),  # pro|cesso (6.1) = processo
        '6.1': (1, 0),
        '6.3': (2, 0),   # di voi
        '6.9': (0, 0),   # cro|ce (7.1) = croce
        '7.1': (1, 0),
        '7.3': (2, 0),   # a voi
        '7.6': (1, 1),   # gli | togha (tolga? toglia?)
        '7.9': (1, 1),   # ctt (che?) | credo
        '8.2': (2, 0),   # el diavolo
        '8.3': (2, 0),   # in corpo
        '9.1': (1, 0),   # egl'è
        '9.4': (2, 0),   # de Rossi
        '9.5': (2, 0),   # da Pistoia
        '9.6': (2, 0),   # che sta
        '9.7': (0, 1),   # E ({T}): 'in casa' is wanted, the key gives e
        '10.3': (0, 1),  # DETTMO: dett[o]mi, letters supplied
        '10.7': (2, 0),  # la fine
        '11.3': (0, 1),  # CAUARED: cavare with a stray d
        '11.5': (2, 0),  # di bocha
        '11.8': (2, 0),  # è p[er]son|a (12.1) = è persona
        '12.1': (0, 0),
        '12.7': (2, 0),  # si può
        '12.9': (2, 0),  # di me
        '13.1': (2, 0),  # di loro
        '13.7': (2, 0),  # che ssi
        '14.9': (0, 1),  # I (w): no sense alone before 10/3
        '14.15': (2, 0), # e cuel|o (15.1) = e quello
        '15.1': (0, 0),
        '15.2': (0, 1),  # ERDINO: ordinò wants o for the e
        '15.3': (2, 0),  # la morte
        '15.6': (2, 0),  # e mostra
        '15.11': (2, 0), # a voi
        '16.1': (0, 0),  # GG|I: one unread word with 15.12
        '16.3': (0, 1),  # DUSTRIA: [in]dustria, letters supplied
        '16.7': (2, 0),  # e se
        '16.8': (0, 0),  # u|edessi (16.9) = vedessi
        '16.9': (1, 0),
        '16.10': (2, 0), # o intendessi
        '16.12': (2, 0), # di cert|o (17.1) = di certo
        '17.1': (0, 0),
        '17.3': (2, 0),  # in persona
        '17.4': (0, 1),  # AUDIATEUI: not a word (abbiatevi? aiutatevi?)
        '17.6': (2, 0),  # ce (che, as 3.6) | bisogna
        '17.7': (2, 0),  # che og|ni (18.1) = che ogni
        '18.1': (0, 0),
        '18.4': (2, 0),  # p[er] la
        '19.1': (0, 0),  # ATON|GASO: one unread word with 18.11
        '19.2': (3, 0),  # ve lo dica
        '19.9': (1, 1),  # non | bisogno: the key now gives bisogno, the sense wants bisogna; kept a hole
        '24.1': (0, 0),  # EAD|NO: one unread word with 23.14
        '24.2': (0, 1),  # CERTISSIGD: certissimo wants m, o
        '24.3': (2, 0),  # da altri
        '24.7': (0, 1),  # OGNIA: not a word as written
        '25.1': (2, 0),  # in casa
        '26.6': (2, 0),  # gli crede
        '27.3': (2, 0),  # mi pare
        '27.4': (2, 0),  # si ghoverno
        '28.3': (2, 0),  # à scritto
        '29.5': (2, 0),  # la Chiesa
        '29.6': (2, 0),  # di Pisa
        '30.3': (2, 0),  # al popolo
        '30.4': (0, 1),  # RIPUTAADNE: riputazione wants zio for adn
        '33.5': (2, 0),  # da Castelo
        '36.3': (1, 0),  # gl'imbasciadori
        '23.8': (0, 0),  # null sign
        '23.10': (0, 0),
    },
}
READ_CODES = {'12'}


def rows(f):
    u = set(UNREAD[f].split())
    for r in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'):
        if r['kind'] not in 'CN' or not r['text'].strip():
            continue
        k = f"{r['line']}.{r['pos']}"
        if k in OVERRIDE[f]:
            rd, h = OVERRIDE[f][k]
        elif r['kind'] == 'N':
            rd, h = (1, 0) if r['text'].strip() in READ_CODES else (0, 1)
        elif k in u:
            rd, h = 0, 1
        else:
            rd, h = 1, 0
        d = decode.word(r['text'].split()).upper() if r['kind'] == 'C' else f"[{r['text']}]"
        yield k, r['kind'], d, rd, h


if __name__ == '__main__':
    TR = TH = 0
    for f, doc in (('t252.tsv', '2320'), ('t142.tsv', '2307')):
        R = H = 0
        for k, kind, d, rd, h in rows(f):
            R += rd; H += h
            if '--list' in sys.argv:
                print(f'{f[1:4]} {k:>6} {kind} {d:<16} read {rd} hole {h}')
        print(f'{doc} ({f}): {R} of {R + H} cipher words read, {H} holes = {R / (R + H):.1%}')
        TR += R; TH += H
    print(f'both: {TR} of {TR + TH} = {TR / (TR + TH):.1%}')
