# 0828: the Constable to Villahermosa, Madrid, 28 August 1675 (Mss/2410 ff. 169r-170r, images 169 right, 170 left), read with key v9

Strict count of 22 Dec 2026 (after the independent check): `scripts/judge.py` now aligns each letter as one stream, so every group of a judged line belongs to a word: a word whose group was dropped at a line edge is a hole, and a word broken across a line end is judged with the groups on both sides of it. The departure marks were set again by the judge (5 lines); the words of the reading are unchanged.

Recount of 22 Dec 2026, later (eighth round): judged again word by word against **key v9** (`verification/key_v9.tsv`, passed held-out C12: char 0.9071 against a best control of 0.2194) with `scripts/judge.py`, whichever way each word moved; departure marks whose words key v9 gives were removed, words it does not give were marked. Notes that cite key v8 are from the key v8 reading.

Recount of 22 Dec 2026 (eighth Villahermosa round, lead agent Claude Opus 5.5): this file is the 21 Dec key v7 reading, judged
again word by word against **key v8** (`verification/key_v8.tsv`, passed held-out C11: char 0.8688 against a best control of
0.2027) with `scripts/judge.py`: a word is plain only where the key v8 values of its groups spell it (spelling normalised as stated
in that script); every other word carries «...»[...] and counts as a hole, and departure marks whose words key v8 now gives were
removed. A few unread places that key v8 now reads were re-read by hand (listed in NOTES.md). Notes citing key v7 are from the
21 Dec reading and give the key v8 value beside it where the two differ.

Draft reading by an AI agent (Claude Opus 5.5, lead of the sixth Villahermosa round), 21 Dec 2026; no person has checked it.
Input: the settled transcription of the fifth round (`0828_final.tsv`: blind readers P and Q, third blind call by reader T,
two places named by the lead on a crop, 0828-19 and 0828-25), decoded with key v7 unchanged (`verification/key_v7.tsv`,
passed held-out C9: char 0.8910 against a best control of 0.2245) into a file since removed (key v9's decode is `decryption/0828_keyv9.txt`). No decipherment of the
time is known for this letter (Inventario VII, Mss/2410 no. 50, "en cifra en su mayor parte"): every word rests on key v7.

Conventions as in `0913_reading_keyv5.md`: plain words = settled groups with key values unchanged, joined into words by the
reader; «word»[...] = a word with a departure (`emend`: a key value changed, with the reason; `supplied`: a value for a code
not in the key); `[?: ...]` = unread. A word that rests on a place the lead named on a crop is marked † (counted, and listed
under the table).

## Text

{clear, 169R l1-7: the opening of the letter, in clear}

**169R l8** del estado de esas cosas mo-

**169R l9** uimientos de nuestros exercitos y

**169R l10** discurso que V.E. hace sobre la

**169R l11** opinion que V.E. juzga puede in-

**169R l12** -fluyr la [?: y l 79 20 = s e tu d; perhaps "quietud"] en que se man-

**169R l13** «-tienen»[emend: z = r in key v8; en by sense] por esa parte nuestras ar-

**169R l14** mas y obseruancia en que se es-

**169R l15** -«ta»[emend: 74 = iu 75 = ta in key v9; ta by sense] de los mouimientos de «franceses»[emend: pan = eses in key v8, the end of a nation's name; franceses by sense]

**169R l16** de todo quedo enterado y «auisa-»[emend: 28 = u in key v8 (key v7: ui); aui by sense]

**169R l17** -re de estas noticias si «conui-»[emend: 25 = m in key v8 (key v7: ta); n by sense]

**169R l18** -niere como V.E. me preuiene y pa-

**169R l19** -sare a decir [?: ab id 38 p y 52 eb = an si do a s ui en] re-

**169R l20** -ciuidas las de los buenos su-

**169R l21** -cesos de la Alsacia y de Treue-

**169R l22** -ris y aunque de estos no ha llegado

**170L l1** asta aora la confirmacion ya

**170L l2** que por «ambas»[emend: ab = an in key v8; am by sense] partes se a logra-

**170L l3** -do el descalabro de «franceses»[emend: pan = eses in key v8; franceses by sense] espe-

**170L l4** -ramos que el principe de Ora-

**170L l5** -nge a uista de esto se arime

**170L l6** [?: a 5 = p n] a hacer por ahi con su exer-† 

**170L l7** -cito lo mismo y que V.E. le «alentara»[emend: 77 = ti in key v8; ta by sense]

**170L l8** a ello procurandose o-

**170L l9** -bre algo y que no se malogre el t-

**170L l10** -rauaio que a costado a V.E. el ma-

**170L l11** -ntenerse en la «postura»[supplied: 29 not in key v8; tu by sense] que se ha [?: 170L l12 uy = por, then the closing signs]

{clear, 170L l13-20}

**170L l22** «el»[emend: no group of this line gives it in key v8; el by sense] «Consejo»[supplied: tres = conde in key v8 (key v7: seio), the end of "Consejo" in training]† de Flandes ha hecho consulta con-

**170L l23** -tra esto

## Words resting on the lead's naming (†)
- "exer-" (170L l6, the group read `71 9` at place 0828-19, value xe r): one word half.
- "Consejo" (170L l22, place 0828-25, `tris` named `tres`): already a departure.

## Sense (draft)
The Constable has learnt the state of things there, the movements of our armies and Villahermosa's reasoning on how far he
can influence [...] in which our arms there are kept, and the watch on the movements of the French; he will report the news
if needed, as asked, and will say that the good news of Alsace and Trier was [well?] received. Although no confirmation has come
yet, the French having been defeated in both places, "we hope that the Prince of Orange, seeing this, will move up to act with
his army in the same way, and that Your Excellency will encourage him to it, so that something is done and the labour it
has cost Your Excellency to hold the position he has is not wasted." The Council of [...] has made a consultation against this.
