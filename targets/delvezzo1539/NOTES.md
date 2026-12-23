# Gerolamo del Vezzo, two letters in his first cipher, 20 December 1539 and 27 August 1540 (ASF, Mediceo del Principato 337 c. 330, 353 c. 337; part of catalogue 2337)

Status: in progress (66 of 100 cipher words read: 50 of 82 in the first letter, 16 of 18 in the second; gaps still workable). No page yet.

Contributed by Yassin En Naimi (GitHub yakinopilsindaco), issue #3013, 21 Dec 2026: transcription, key, reading and translation, with AI
agents (Gemini, Claude, Codex). Checked on the images here on 22 Dec 2026; two words of L1 (*essere*, *pensione*) were added by that check.

Licence: the transcription, key, reading and translation are Yassin En Naimi's, released under CC BY 4.0 in issue #3013. The archive's images are not covered: none is in this repository or on the site.

## Documents

- **L1**: Archivio di Stato di Firenze (ASF), Mediceo del Principato (MdP) 337, c. 330r-v. Del Vezzo, "Barzalona" (a cover name; the catalogue takes it for Modena), 20 December 1539. Images 337/0668_C_330_R, 0669_C_330_V.
- **L4**: MdP 353, c. 337r-v. Del Vezzo, "Barzalona", 27 August 1540, to Niccolò Campana. Images 353/0682_C_337_R, 0683_C_337_V.

Both are clear letters with words and names in cipher, and no period decipherment. L4 has a pencil note, "frate Archangelo", above the first
code (ZZ) on the recto. The contributor did not mention it. It looks later than the letter, and it agrees with the key.

One catalogue entry, three ciphers. Issue #3013 covers four letters in three keys, so by the rule "one key, one entry" they are three folders: `delvezzo1539` (L1 and L4), `campana1540` (L2) and `delvezzo1541` (L3).

## Key

`key.tsv`: vowels as letters (four or five signs each), consonants as figures, doubles 25 cc, 30 bb, 38 ss, 44 pp, 46 tt, and code pairs for
names. The values come from decipherments of the time written between the lines of ten other letters: MdP 342 cc. 1r, 5r, 8r, 14r, 33r, 55r;
344 c. 69r; 349 cc. 295r, 342r; 354 c. 58r.

- **h = o is glossed.** The contributor counted it by use in L1 alone. The period hand glosses it in *risposi* and *milano* (342 c. 5r), *rospigliosi* (342 c. 1r; 344 c. 69r) and *milano* and *aviso* (349 c. 342r).
- **t, a short crossed stroke, is i and sometimes e**: i in *dire* (342 c. 14r), e in *pace* (342 c. 1r). It is easily taken for f (= e).
- 29 = mm (*condemmato*, L1) has no gloss in the letters. The value is from DECODE R6011, as the contributor reports it (issue #3013, 22 Dec 2026); the table was not seen here. It was filed as nn, from the sense. The word stays a hole.
- R6011 is this key, by the same report. It also gives 55 = rr, 70 = zz, Kk = *Imperatore*, KK = *Francia*, mm = *Silvestro Aldobrandini*. It has no value for 51, 81, 82, 83, 94, 97, 98, 6g. and &p. R6012 is Campana's key; R6321 and R6712 are not del Vezzo's.
- No gloss found for Mm, SS, 51, 81, 82, 83, 94, 97, 98, 6g., &p. on any of the ten letters.
- KK is glossed *Cesare* or *l'Imperatore*, and also *francia* (342 cc. 1r, 8r; 354 c. 58r). In L1 and L4 a person other than the king is meant, so it is read *Cesare*.

## Count

Unit: one Italian word wholly or partly in cipher; one code = one word; a word divided between two lines counts once. A word with a letter supplied
or corrected, a value without a gloss, or an unglossed code is a hole.

| Letter | As submitted | Here, 22 Dec 2026 |
|---|---|---|
| L1 | 48 of 83 | 50 of 82 |
| L4 | 16 of 18 | 16 of 18 |
| Both | 64 of 101 | 66 of 100 |

The total in L1 falls by one because two of the "unread groups" are one word, *pensione*. The 32 holes of L1: 16 codes without a gloss (51 four
times, 81, 83 and SS twice, 82, 94, 97, 98, 6g., &p.); aA on the verso (glossed *Lucca*, but a person here); six groups not read (r01 two, r05 one,
r06 two, r07 one); and *[essequir], [la], [governarmi], [risposi], [alcuna], [tenga], [condemmato], [tacere], [sapir]*. The 2 holes of L4: *[morte]*, *Mm*.

For the whole issue (four letters) the submitted count is 92 of 138, or 91 without the values taken only from DECODE R6020; with the two words added
here it is 94 of 137.

## Check on the images (22 Dec 2026)

An AI agent read the signs from the image first and compared them with the contributor's text afterwards. L4 agrees sign by sign, except that the last sign
of *Cibo* is h, not 6 (both = o). In L1 every group that is not under the show-through agrees in its reading. Three signs differ; one changes
a word form and none the count: r10 38 g (not t), r16 t 15 (not f 15, so *il vero*, not *el vero*), r21 10 t (not 10 d). The clear word after 83 in r05 is *stava*, not *stima*.

**The show-through of L1.** The verso image was mirrored and fitted onto the recto, so that ink of the two sides could be shown in two colours. That gave:

- r07: z 38 l 16 f = *essere*, then clear "restituito"; and 2 z 39 18 t h 39 f = *pensione* (a word also glossed in 342 c. 1r). Counted.
- r01: "ho 2 x 16 · 15 q 41 6" = perhaps *parlato*, then perhaps 6g. Not counted.
- r06: 5 x 18 g = perhaps *casi*; the clear word before looks like "conformandomi". Not counted.

So the remaining groups can still be worked from the online images, and it is not true that only the leaf can settle them.

More than 40 values of the key were seen in place under their glosses, covering every letter of the key and the codes ZZ, R., KK, Rv, aA, HS, Y, PP, yY, H., EE, DD, &&, Sſ and Ll.

Statistical test (`python docs/_validate.py delvezzo1539`, codes left out): pass. The key scores -2.06 per letter; the best of 200 random keys -3.39, the best key fitted to shuffled signs -2.57.

## Transcription doubts

- z and 2 (L1 throughout) - read: z where the word needs e, 2 where it needs p; checked: image, decode; the shapes overlap in this hand
- h, 6 and b (L1, L4) - read: all o; checked: image, decode; the value is the same
- 9 and q (L1, L4) - read: both a; checked: image, decode; the value is the same
- t and f (r16, r21) - read: t = i; checked: image, decode; short crossed stroke, as in 342 c. 14r
- 38 in *essere* (r07) - read: ss; checked: image, decode; partly covered by the ink of the verso
- sign after 4 (L4, *morte*) - read: not read; checked: image, decode; under a stain, 40 would give *morte*
- g in *cardinale* (L4) - read: i; checked: image, decode; faint
- Ll (L1 r27) - read: Ll; checked: image; the first letter is not clear, the sense wants the king

The clear text around the cipher is the contributor's; only the cipher signs were compared throughout.

## Prior art

Catalogue vetting of 6 Nov 2026: DECODE, Tomokiyo's Cryptiana, Lasry's list, the printed inventory (Carteggio universale di Cosimo I, vol. I, "Parzialmente in cifra"), Desjardins III and web searches gave no decipherment. On 22 Dec 2026 the HCPortal AI register (local copy) has no entry for these writers or volumes, and one more web search found nothing. DECODE was not searched again. No claim of a first decipherment is made.

## Remaining gaps
- L1 r01, r05, r06, r07: six groups under the show-through or smudged - blocker: workable; go on with the separated layers, starting from *parlato*, 6g. and *casi*
- L1 codes 51, 81, 82, 83, 94, 97, 98, 6g., &p., SS, and L4 Mm - blocker: workable; filze 337-354 were not paged through for other glossed letters; the key table DECODE R6011 has no value for the figures (contributor's report, 22 Dec 2026)
- L1 aA (verso) as a person - blocker: too-short; once
- L1 letters left out or wrong as written (*tac[e]re, sapi[r], teng[a]*) and 29 = mm - blocker: too-short; the sense fixes the words, no source confirms them
- L4 *[morte]* - blocker: illegible; stain after the 4

## Escalation
- [ ] siblings: the ten glossed letters were used; the rest of the network's letters were not paged through
- [x] clear-pages: neighbouring leaves are clear letters, none a decipherment (catalogue vetting, 6 Nov 2026)
- [x] known-keys: DECODE R6011 is this key; it gives no value for the open figures (contributor's report, 22 Dec 2026)
- [x] print: inventory, Desjardins III, Tomokiyo, Lasry, HCPortal register: nothing
- [ ] key-rebuild: 51, 81, 83 and SS recur and may yield to context
- [ ] retry: read r01 and r05-r07 again on separated layers

## DECODE

R6020 is not used for these two letters.
