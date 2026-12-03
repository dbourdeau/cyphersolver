import json,sys,collections,subprocess
sys.path.insert(0,'<workdir>/zab_reading_b3b'); sys.path.insert(0,'<workdir>/zab_reading_b3b/src')
import gaps,gists
rows=json.load(open('src/counts.json'))
LAB={'292':'292','293':'293','294':'294','296':'296','297':'297','298a':'8 Dec','298slip':'slip','298b':'298','300':'300'}
import prior
H="| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
L=[H]; tot=collections.Counter()
for r in rows:
    sp=r['S']+r['P']; g=r['B']+r['Wk']+r['D']+r['D2']; o=r['O']+r['Nn']+r['F']; gp=r['N']+r['U']
    assert sp+r['T']+gp==r['W'] and g+o==gp
    L.append(f"| {r['title']} | {r['date']} | {r['G']} | {r['M']} | {r['W']} | {sp} | {r['T']} | {gp} | {r['B']} | {r['Wk']} | {r['D']} | {r['D2']} | {g} | {o} | {100*sp/r['W']:.1f}% |")
    for k,v in dict(G=r['G'],M=r['M'],W=r['W'],sp=sp,T=r['T'],gp=gp,B=r['B'],Wk=r['Wk'],D=r['D'],D2=r['D2'],g=g,o=o,O=r['O'],Nn=r['Nn'],F=r['F'],tov=r['tov']).items(): tot[k]+=v
L.append(f"| **All nine** | | {tot['G']} | {tot['M']} | {tot['W']} | {tot['sp']} | {tot['T']} | {tot['gp']} | {tot['B']} | {tot['Wk']} | {tot['D']} | {tot['D2']} | {tot['g']} | {tot['o']} | {100*tot['sp']/tot['W']:.1f}% |")
def plus(k): return ' + '.join(str(x) for x in k)
sums=f"""- Word groups: {plus([r['W'] for r in rows])} = **{tot['W']}**.
- Read from S/P: {plus([r['S']+r['P'] for r in rows])} = **{tot['sp']}** = {100*tot['sp']/tot['W']:.1f}% of {tot['W']}.
- T used: {plus([r['T'] for r in rows])} = **{tot['T']}** ({tot['tov']} of them replaced by a guess because the T value breaks the sense).
- Gaps: {plus([r['N']+r['U'] for r in rows])} = **{tot['gp']}**.
- Guesses: B {tot['B']} + W {tot['Wk']} + D {tot['D']} + D2 {tot['D2']} = **{tot['g']}**. None is counted as read.
- Left open: {plus([r['O']+r['Nn']+r['F'] for r in rows])} = **{tot['o']}** ({tot['O']} inside a sentence, {tot['Nn']} opening/closing groups, {tot['F']} dashes in the line).
- Check: {tot['sp']} + {tot['T']} + {tot['g']} + {tot['o']} = {tot['sp']+tot['T']+tot['g']+tot['o']} (= {tot['W']})."""
# guesses seen in more than one despatch
by=collections.defaultdict(list)
for d in gaps.G:
    for c,(k,g,r) in gaps.G[d].items():
        if k in('B','W') : by[c.lstrip('?')].append((LAB[d],g,k))
rep=['| group | guess | class | despatches |','|---|---|---|---|']
for c in sorted(by,key=lambda x:(int(''.join(ch for ch in x if ch.isdigit())),x)):
    if len(by[c])>1: rep.append(f"| {c} | {' / '.join(sorted(set(g for _,g,_ in by[c])))} | {'/'.join(sorted(set(k for *_,k in by[c])))} | {', '.join(d for d,*_ in by[c])} |")
nrep=len(rep)-2
# guesses here that match a guess for the same group in batches 1, 2 or 3a (first letters agree)
def norm(x): return x.strip('-').lower()[:3]
old=['| group | guess here | despatches here | same guess earlier in |','|---|---|---|---|']; diff=['| group | guess here | despatches here | earlier guess | earlier despatches |','|---|---|---|---|---|']
for c in sorted(by,key=lambda x:(int(''.join(ch for ch in x if ch.isdigit())),x)):
    if c in prior.P:
        gh=sorted(set(g for _,g,_ in by[c])); pe=[(d,g) for d,k,g,_ in prior.P[c] if k in('B','W','D2') and g]
        same=[d for d,g in pe if any(norm(g)==norm(x) or norm(g) in x.lower() or norm(x) in g.lower() for x in gh)]
        oth=[(d,g) for d,g in pe if d not in same]
        if same: old.append(f"| {c} | {' / '.join(gh)} | {', '.join(d for d,*_ in by[c])} | {', '.join(same)} |")
        if oth: diff.append(f"| {c} | {' / '.join(gh)} | {', '.join(d for d,*_ in by[c])} | {' / '.join(sorted(set(g for _,g in oth)))} | {', '.join(d for d,_ in oth)} |")
nold=len(old)-2; ndiff=len(diff)-2
md=f"""# Zabłocki, Berlin Oct-Dec 1792: reading of nine newly decoded cipher pieces (batch B3b)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** Eight despatches and one cover slip now have a running French text and an English translation: Nos 292, 293, 294, 296, 297, the despatch of 8 Dec (file 298a, header "N. 29x."), the slip of 8 Dec, No 298 of 11 Dec (file 298b) and No 300. {tot['sp']} of {tot['W']} word groups ({100*tot['sp']/tot['W']:.1f}%) are read from S/P key values. {tot['T']} more rest on tentative (T) values. Of the {tot['gp']} gaps, {tot['g']} carry a guess shown in angle brackets and {tot['o']} are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: `READING_No292.md`, `READING_No293.md`, `READING_No294.md`, `READING_No296.md`, `READING_No297.md`, `READING_No298a.md`, `READING_No298slip.md`, `READING_No298b.md`, `READING_No300.md`. Inputs were read only: the decodes in `<workdir>/zablocki1780/stamp_decode_b3_114906/`, the transcriptions in the `stamp_read_b3_zab_read_b3_w5` to `w9` folders that hold each number, and `key_v6_3.tsv`. The gap tables of batches 1, 2 and 3a were consulted for earlier guesses on the same groups. No outside source was consulted.

Check tool: `python3 -I build.py` recounts every piece from the transcription and the key, compares with `COVERAGE.tsv`, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group, and that every T group is marked or replaced. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per piece

{chr(10).join(L)}

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence and the dashes in the line that the decoder counts as groups.

Sums, written out:

{sums}

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

## Gist of each piece

""" + '\n\n'.join(f"**{r['title'][0].upper()+r['title'][1:]} ({r['date']}).** {gists.GIST[r['d']]}" for r in rows) + f"""

## The 297/298 numbering

- Three pieces carry the dates 4, 8 and 11 Dec. The first has a clear "No. 297.", the third a clear "Nro. 298."; the second has a damaged "N. 29x." (7 or 8, per the transcription header).
- The text fixes their order. No 297 (4 Dec) says Count Charles Brühl will explain the points in the King's orders of a November date left blank. The 8 Dec despatch opens with Brühl having just explained the orders "du 10 Novembre", and dates itself again by "avant-hier le 6". No 298 (11 Dec) says the King will have read "l'explication que Charles [Brühl] m'a donnée sur la retraite subite des armées combinées", which is the 8 Dec text.
- So the 8 Dec despatch is a despatch of its own, written between No 297 and No 298. The text does not state its number. Either 297 or 298 was used twice; the reading cannot say which.
- The slip of 8 Dec is a cover note to a minister sent with "mon rapport au Roi", asking for a trusted decipherer so that "notre ami" is not compromised. It fits the 8 Dec despatch, which rests on Brühl's confidences (that "notre ami" is Brühl is the editor's inference). It shows the 8 Dec report travelled by a side channel with special handling. That may be why its number is out of series; the slip does not say so.
- What would settle it: the abraded digit on s409R, and any register or docket number on the Warsaw side. Neither was looked at here.

## Guesses that recur

{nrep} groups without a key value take the same guess in two or more pieces of this batch.

{chr(10).join(rep)}

{nold} groups take a guess here that an earlier batch (1, 2 or 3a) already made for the same group. These are the first candidates for a key update, after a check against the scans.

{chr(10).join(old)}

{ndiff} groups take a guess here that differs from an earlier batch's guess for the same group. Some differ only in form (the same syllable spelt two ways, as prè- / prêt); where the words differ, both cannot be right unless the group has two values.

{chr(10).join(diff)}

## Main candidates for key review

Each reading file lists its own in section 5. The ones that recur or matter most:

- 1010 "-cki" (T) follows "Mr Ignace", "Mr Szczęsny" and "le Comte .. à Stockholm" (Nos 297, 300): Potocki, as batch 1 proposed from No 262.
- 2383 "cher-" (T) reads as chez three times in No 296. 2771 "délai" (T) stands where dans is wanted (8 Dec) and where a participle is wanted (No 293). 2451 "connoiss-" (T) stands once where dans is wanted (No 293).
- 3165 "expédi-" (T) reads as exhort- (No 294). 1266 "con-" (T) reads as secret (No 298). 2385 "frère" (T) reads as chiffre (slip). 1333c "tribu" (T) reads as -sol- (8 Dec). 3051 "Electo-" (T) reads as elle (No 293). 1338 "trouppes" (T) reads as sond- again (8 Dec).
- 3373 "[?]" (T) is a question mark twice in No 293. 147 "ici" (T) is Juillet, 2223 "beau" (T) is Bas-, 2375 "avoir" (T) is château, 1143 "répondu" (T) is répan-: each the other value already on record.
- Under-letter codes with no entry of their own, decoded through the bare number: 2243a and 2257e (Bru-, not but / Brunswick), 22c (an h-syllable, not hier), 2805c (désa-), 2704e (coû-), 2766b (défa-), 752p (per-).
- Brühl is spelt 2243a or 2242b or 2257e + 22c or 32c or 35 or 1 + an l-group, six times in Nos 297, 298 and the 8 Dec despatch.
- 411 "-ment" (S) stands three times where j' or même is wanted (Nos 297, 300). 464 "mouvement" gives Du-mou-ri-er twice and stands once for mon: its value is rather mou-.
- S/P values one digit from the word wanted: 137 for 1037 quelque, 1204 for 1207 Roi (No 292); 2066 for 2060b -ain (No 293); 1051 for 1053 -r (No 296); 800 for 880 Prussien, 464 for 454 mon (No 298); 742 for 741 pas, 2167 for 2170 avec (No 300); 616 for 613 objet, 2724 for 2734 de, 666 for 636 ont (8 Dec). These may be slips in the original or in the transcription; the scans were not looked at for this reading.
- Doubtful groups read with one digit changed (D2), all worth a look on the scans: 852 as 832, 614 618 as 674 678 (No 292); 2438 as 2458 (No 293); 1035 as 1055, 2221 as 3221 (No 294); 1784 as 784 (No 296); 3174 as 374 (No 297); 1613a as 1615a, 270a as 370a (8 Dec); 1701 as 1711, 1044 as 1054 (No 298); 2411 as 2441, 1506 as 1576, 2785 as 2783 (No 300).
- The gazette Nesselrode wants is "de 3311 -ve" in No 293 and "de ?3341 -ve" in No 294. One of the two is wrong; the name is not recovered.
- 621 (No 294), 35 (Nos 296, 298, 8 Dec), 1485 (No 292 tir-, 8 Dec where -tion is wanted), 2042 (le, Nos 293, 296) and 1134a (re-, Nos 293, 8 Dec) need a decision with the earlier batches in view.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the text spells them. Where a name rests on a guess or on a T value (Wesel, Amérique, Małachowski, Potocki, Brühl, Belle-vue, Rheinsberg, Tourville, Murray as "Me-rai", Mons for the miscoded "Mr"), the tag or the notes show it. These identifications lean on general knowledge of the period and were not looked up.
- Weekdays (Tuesday 30 Oct, Sunday 2 and 9 Dec 1792) are the editor's reckoning, not checked against a calendar source.
- Clear passages in the originals of Nos 292, 293, 294, 296, 300, the 8 Dec despatch and the slip were not transcribed and are not part of this reading; section 4 of each file gives their opening words from the transcription header. Nos 297 and 298 have none.
"""
open('SUMMARY.md','w',encoding='utf-8').write(md)
print(chr(10).join(L)); print(sums); print(nrep,nold,ndiff)
