# Catalogue 2836: Stammbuch of Johann Georg Kronauer, Vienna 1783-92 (OeNB Cod. Ser. n. 4832)

Status: read (466 of 488 cipher signs, 0.955; by words 92 of 97). Fol. 28r and fol. 24r are read; two short names on 31r and 78v are not.

## What it is

The friendship album of Johann Georg Kronauer (c. 1742-1799), a Protestant from Winterthur who taught French in Vienna and belonged to the lodges Zur gekroenten Hoffnung and, after 1786, Zur neugekroenten Hoffnung, the lodge Mozart joined after the merger. Mozart wrote in the album on 30 March 1787. The OeNB catalogue lists entries in cipher on fol. 24r, 28r, 31r, 37r and 78v. On inspection 37r (Latin) and 37v (Greek) are clear text; the cipher places are 28r, 24r, 31r and 78v.

- **Fol. 28r** (canvas 65): a whole entry in an invented cursive alphabet. "Der freye Mensch aus meiner Republick": a utopia in which nature builds a man's palace, no prince or senate rules, all things are shared, and God is praised by deeds. Signed "getraeumt und gezeichnet von Paul Malwieur", "Wien im Oct", with a year in cipher digits (5?85, a Masonic year: 5785 = 1785 if the unread digit is a 7). The year 1785 is the year of Joseph II's Freimaurerpatent (11 December 1785), which put the lodges under state control.
- **Fol. 24r** (canvas 57): three lines up the left margin, beside a drawing of two children at a pyramid with a key, a cross marked M and a radiant saltire below, in a second alphabet of dotted strokes: "selbst durch diese drey, bleibt unsre freundschaft ewig" ("even through these three, our friendship stays eternal"). What "these three" are is not stated; the three emblems drawn below are the obvious candidates (inference, not in the text).

## The systems

- **28r**: simple substitution, one invented sign per letter (S01-S23 in key.tsv), word spaces and capitals kept, umlauts written as vowel + e. The writer used one sign for b and p (S02) and one for u and v (S19), as German writing of the time often did; the reading gives the letter the word needs (POLYPHONY in replay.py). The date uses three digit signs.
- **24r**: a stroke alphabet in which a dot tells look-alike letters apart: b and d are one bar with the dot on the right or left, u and n one dash with the dot below or above, c and h one L without and with a dot, e and y one 7 without and with a dot. Two forms are found for d and for r.

## Reading

See reading.md and translation.md. Method: on 28r, short words were read from their shape (the three-sign word "hat" with the same sign at both ends of "ihm"/"hat", then "Die Natur hat ihm den"), and each new word fixed more signs; repeated words confirm the key (Mutter ist Mutter, Kinder sind Kinder, Natur twice, Alles/Allen). On 24r a word-pattern search on the first six words allowed only "selbst durch diese drey bleibt unsre"; the same key then turns the two words left out of the search into "freundschaft ewig".

## Transcription doubts

- 28r title, "Republick" - read: 9 signs, R e p u b l i c k; checked: image, blind sheet KR item 21 (9 signs); the c (S03) was first missed. The R and e signs are unusual in form (marked ?); item 30 (e) was void.
- 28r title, "freye" sign 4 - read: y (S23); checked: image, blind sheet KR item 29 (not the z of "zu").
- 28r line 6 "Allvater" and sig2 "von" - read: the u sign S19 for v; checked: image, blind sheet KR item 32 (a loop, not a plain stroke).
- 28r b/p (S02) - read: b or p as the word needs; checked: image; one sign for both, so no eye can separate them (17 places).
- 28r f/k (S06/S10) - read: loop f, hook k; checked: blind sheet KR items 1-11 (all as expected).
- 28r capitals M/G (S12/S07) - read: distinct; checked: blind sheet KR items 12-17 (all as expected).
- 28r "bequem" q (S15) - read: q; checked: image, blind sheet KR item 18 (6 signs); only occurrence.
- 28r line 7 "mehrere" - read: as written; checked: image, blind sheet KR item 19 (7 signs); signs marked ? for faintness.
- 28r sig2 "Malwieur" - read: M a l w i e u r; checked: blind sheet KR items 24 (8 signs), 26 (4th sign = W of Wien), 27 (differs from the l). The name is not otherwise identified.
- 28r date - read: 5 # 8 5; checked: image, blind sheet KR items 25 (4 signs), 33 (1st = 4th), 34 (3rd = 8), 35-36 (2nd is a J-like or sideways-V sign, 1st looks like 5). The 2nd digit is left unread.
- 24r line 1 word 4 sign 1 (drey) - read: d (a slanted bar with dot left); checked: image (Claude's independent first transcription has the same sign); "frey"/"zwey" would need a different sign.
- 24r line 1 word 4 sign 4, line 2 word 4 signs 2 and 4 - read: y, w, g; checked: image; each occurs once.
- 24r line 2 word 1 sign 1 - read: b (bar with dots both sides, left dot faint); checked: image.
- 24r line 3 - read: not read (4 signs: dash with dot above, left triangle, 7, dash with dot below, then a full stop); the key gives "naeu", not a word.

## Remaining gaps

- 28r date, 2nd digit - blocker: illegible (the sign does not match a digit with certainty at 1047 px).
- 24r line 3 (4 signs) - blocker: workable; the key output is not a word (perhaps initials or an abbreviation).
- 31r (dated 25.09.1784), 2 words, about 12 pigpen signs - blocker: too-short; a different pigpen key from the one on the title page (that key gives "mrahr craccig").
- 78v, a 5-sign pigpen signature - blocker: too-short; the title-page key gives "aqdhh".

The album's title page (canvas 9) also carries a two-line pigpen inscription by J. Bauernjoepel (1783), read 10 of 12 words by the Duet agent ("Dieses Blat ist allen [..] die sind, gewesen sind, und sein werden. Von [..] aufrichtigen Bruder J. Baurnjoebel"). It is not one of the catalogue's cipher places and is not counted or claimed here.

## Checks

- `python3 replay.py --write`: 94 words, 93 with a reading; decryption.txt written.
- `python3 docs/_replay.py kronauer2836 --check`: reproduces; every difference is a declared b/p or u/v alternative or a hole.
- `python3 control.py`: 28r 84/84 words with key.tsv, 5000 random keys mean 0.01, max 4; 24r 8/8, random max 0.
- Blind sheet KR (williams_blindcheck_20261217): key hashed and stored on Drive before the sheet; reader 1 got the check item right and 31 of 35 items as expected; the other four were taken into the reading (above).
- Claude (lead) checked the 28r key against the OeNB image word by word and made an independent first transcription of 24r before the Duet agent's reading; the two agree sign for sign.

## Who

William L. L. Williams V (williamsv) directed the work and read sheet KR blind. The Duet agent (Anthropic Claude) found both keys and the readings; Anthropic Claude Opus 5.5 (lead) checked them against the images, built the blind sheet, and wrote this folder.
