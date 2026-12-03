# Reading: Meyerfeldt to the King, view 143535 ("d. 15 Januarij", 1712 or 1714), read in part

Riksarkivet, Pommeranica vol. 149 (SE/RA/2404/I A 2/149), sample view 20261113_143535. Decode: `decryption.txt`
(`python3 decode.py transcription/143535_block1.txt transcription/143535_block2.txt`). Key: `key.tsv`.

Conventions: plain = sure (every sign read, value from the key); `{x}` = probable (one value or one sign chosen by sense);
`[x]` = restored (letters not carried by the signs); `‹…›` = unresolved. The cipher has no word division and no
punctuation: both are supplied.

## Reading

Block 1 (lines 1-10 of the manuscript):

| L | decode | reading |
|---|---|---|
| 1 | diemos?ko(v\|w)itschedeserteurssosi{20}ch‹…› | Die {moskowitsche} Deserteurs, so sich (20) ‹…› |
| 2 | gehr(v\|w)enigeunduberaletzliche‹…› | {sehr} wenige, und über a‹…› letzlich e‹…› |
| 3 | s(ei\|ie)nmochtenhabe(v\|w)engenlehgenh(ei\|ie)r | {sein} {möchten}, {habe} ‹wengen› ‹lehgen› {hier} |
| 4 | ge(v\|w)esennachsch(v\|w)edengse‹…›ntauchch | gewesen, nach Schweden [gesant], auch ‹ch› |
| 5 | d(ei\|ie)sonicht(v\|w)egkrigenkonnenzu | {die} so nicht wegkrigen können, zu |
| 6 | besserersicherh(ei\|ie)tundaufrichtunget‹…› | besserer {Sicherheit} und Aufrichtung ‹et…› |
| 7 | d(ei\|ie)regimenter(v\|w)ert(ei\|ie)⟨k?⟩letsodass(ei\|ie) | {die} {Regimenter} {verteilet}, so dass {sie} |
| 8 | nichtnnutzdasbrotessenbsim‹…› | nicht [u]nnütz das Brot essen, bis m[an] |
| 9 | sienachsch(v\|w)edensichersenden | sie nach Schweden sicher senden |
| 10 | kan | kan. |

> Die {moskowitsche} Deserteurs, so sich (20) ‹…› {sehr} wenige, und über a‹…› letzlich e‹…› {sein} {möchten},
> {habe} ‹wengen› ‹lehgen› {hier} gewesen, nach Schweden [gesant], auch ‹ch› {die} so nicht wegkrigen können, zu
> besserer {Sicherheit} und Aufrichtung ‹et…› {die} {Regimenter} {verteilet}, so dass {sie} nicht [u]nnütz das Brot essen,
> bis m[an] sie nach Schweden sicher senden kan.

Clear passage (not cipher; working reading, not checked letter by letter):
> [first word struck out] itzo erhalte(n) Briefe von Stralsund, so nicht 4 Tage alt, vom H. General Major Mevius,
> welcher da allen Fleiß anwendet, alles im größten Stande daselbst zu unterhalten,

Block 2 (2 lines after the clear passage):

| L | decode | reading |
|---|---|---|
| 10 | erlamentiretsehrdas‹…›dasoso(v\|w)on | er {lamentiret} sehr, das ‹…› ‹daso› so {von} |
| 11 | c?cresunndgelrdentclos?et | ‹…› (about 4 words; not read) |

## Translation (English)

> The Muscovite deserters, who (20) ‹…› very few, and ‹…› finally ‹…› might be, ‹…› [those who] were here I have
> sent to Sweden; and those that cannot be got away, I have, for better safety and the restoration ‹…›, distributed
> among the regiments, so that they do not eat the bread uselessly, until one can send them safely to Sweden.
>
> (Clear:) ... I have just received letters from Stralsund, not 4 days old, from Major General Mevius, who spares
> no effort there to keep everything in the best state,
>
> (Block 2:) ... he complains greatly, that ‹…›

Words in brackets in the translation ("those who") are links taken from the general sense, not from the cipher; the
exact construction of lines 2-4 depends on the unresolved words.

## Count (Daniel's word rule; one measure, 24 Nov 2026; corrected 3 Dec 2026 after the maintainer's review of 25 Nov)

| portion | cipher letters | words | sure | probable | restored | unresolved | read (sure + probable + restored) |
|---|---|---|---|---|---|---|---|
| block 1 | 272 | 55 | 33 | 12 | 3 | 7 | 48 (87.3%) |
| block 2 | 54 | 12 | 4 | 2 | 0 | 6 | 6 (50%) |
| letter 143535 | 326 | 67 | **37 (55.2%)** | 14 | 3 | 13 | 54 (80.6%) |

Corrections of 3 Dec 2026 (PR #960 review): (1) the figures "(20)" written in line 1 are not a cipher word: block 1 has
55 words, 41 of them sure before (2)-(3), not 56 and 42; (2) the crossed ei/ie sign XB has no readable order, so *sein*,
*hier* (L3), *die* (L5), *Sicherheit* (L6), *die* and *sie* (L7) take their order from the sense: {probable};
(3) the three m answers of sheet 2411 were "none / other form"; by clause 4 of the frozen rule that form (DM) gets a
new label without a value until a new sheet offers it, so *möchten*, *Regimenter* and *lamentiret* are {probable}.
Before the blind sheet (v1): 41 sure of 68 as then counted (with "(20)"). The letter is under the 95% bar:
**read in part**.

Probable: *moskowitsche* (k sure, m by DM; one small loop XX not read), the six XB words and the three DM words above, *sehr* (the first sign is g by its shape;
"gehr" is no word), *habe* (the stroke under the line is nearly upright: a rather than e), *verteilet* (an extra slanting
H between ei and l, no value adopted), *von* (the "house" is v or w).
Restored: *gesant* (a blot hides one or two signs), *unnütz* (the first u is missing or merged with the humps),
*man* (the end of line 8 is under a blot).
Unresolved: the blot after "(20)" (L1); "a‹…›" and "e‹…›" (L2); ‹wengen› and ‹lehgen› (L3: wenigen / wegen? legen /
liegen?); ‹ch› (L4 end); ‹et…› (L6 end, a blot after t); in block 2 the blot, ‹daso› and line 11.

## Notes
1. **Subject.** The fate of deserters from the Russian army ("moskowitsche") who came over to the Swedes in
   Pomerania: some sent to Sweden, the others put into the regiments for the time being, "so that they do not eat
   the bread uselessly", until they can be shipped safely to Sweden. Then news from Stralsund (Major General Mevius).
   This fits the Russian presence in Swedish Pomerania in 1712-1713; the year (1712 or 1714, by the archivist's
   pencil) is not settled by the text read.
2. **Language.** Early 18th-century chancery German ("Deserteurs", "krigen", "kan", "letzlich").
3. **Author and addressee.** Probably Johan August Meijerfeldt (Meyerfeldt), governor-general of Swedish Pomerania,
   to the King ("au Roy" on neighbouring pieces 143519 and 143531); the page seen has no signature.
