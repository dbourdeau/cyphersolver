"""Apply the contributor's reciprocal two-block key to the five Clay 1881 advertisements and tally, word by word, how many
come out as his reading (issue #1403, Anton Zaytsev). Own code of the review, round 20.

    python decode.py > decode.out

Key (his): a b c d e f g <-> h i j k l m n ; o p q r s t <-> u v w x y z. An apostrophe stands for a doubled letter (the
letter on either side); cipher c, which the key gives as j, also stands for l (his observation: consolation, bless, lesson).
Status per cipher word, set by hand against the printed key output: E = the key output is his reading word; S = it differs
by one or two letters he lists as the writer's or printer's slips (read from the sense); D = he marks the word doubtful.
Labels corrected 7 Dec 2026 after a claims review: the fourth 'sno' of No. 520 (word 21) is a slip like the other three; 'ahpl' (word 22) outputs 'have'; 'mux' (word 25) outputs 'for' but the reading merges it with the next word as 'forgotten', so it is counted as a word-division slip (S).
The script doubles only the PRECEDING letter at an apostrophe, so faany, bleesings, leeter and gueesed are exact only under his either-side rule.
The headings THIRTEEN and THIRTEENTH are plain English and are not counted."""
KEY = {}
for a, b in zip('abcdefg', 'hijklmn'): KEY[a] = b; KEY[b] = a
for a, b in zip('opqrst', 'uvwxyz'): KEY[a] = b; KEY[b] = a
ADS = {
 466: ("Qbe'bl zanoyhgk zahgdy iel'ybgny Khxebgn dbgk Mh'gs suox elzlx fs yuel jugyuchzbug Koxbgn pushnl ql hxl um glplx knoiz fs eupl mux suo nuk iely suo Khxebgn", 'ESEEEEEEEEEEEEEEEESEEEEESEE'),
 467: ("Qbe'bl Suox el'zlx by hnhbg nol'ylk Zxs ugjl fuxh Mh'gs", 'EEEEEEEESE'),
 520: ("MHG'S Khxebgn b'mpl sno ilz'lx zahg lplx zahgel lely 'sno mux fhxdy vhvlxy npk lely' sno fs uqg yqlz Mhg's sno ahpl gu z mux nuz'lg Qbe'bl", 'EEDSEEESSSEEESSSEESESEESEEE'),
 539: ("yloz alheza ahv' bgly' zusus klhxlyz mhg's bhf yzbi yhfl gu fhxdy eugn zbfi xifefilx flyuf lzbfly nuk Jeysuo", 'SEEESEEESEEEESSSSED'),
 753: ("Mhggs Nuk iclyy suo suox Gu fhxd guq zbfl jhguz clyug bmijzbug qbes", 'EEEEEEEEESSSE'),
}
def dec(tok):
    out = ''
    for ch in tok.lower():
        out += (out[-1:] if ch == "'" else KEY.get(ch, ch))
    return out
tot = {'E': 0, 'S': 0, 'D': 0}
for n, (cip, st) in ADS.items():
    toks = cip.split()
    assert len(toks) == len(st), (n, len(toks), len(st))
    print(f'## No. {n}: {len(toks)} cipher words, E {st.count("E")} S {st.count("S")} D {st.count("D")}')
    for t, s in zip(toks, st):
        print(f'  {s} {t:14} {dec(t)}')
        tot[s] += 1
print(f"\nTOTAL {sum(tot.values())} cipher words: exact {tot['E']}, slip {tot['S']}, doubtful {tot['D']}; exact share {tot['E']/sum(tot.values()):.3f}")
