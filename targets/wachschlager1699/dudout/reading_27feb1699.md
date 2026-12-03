# Reading: Georg Wachschlager to Charles XII, Warsaw, 27 February 1699 (cipher passage of image 077)

Riksarkivet SE/RA/2115/I/22/109 (R0003743), Diplomatica Polonica, letters to the King 1699, image 077 right page,
4 lines, 48 groups. Key: TABLE-C06, unchanged. Raw decode: `decryption.txt`. Marks: `[?word]` probable, `[x]` supplied
letters, `[...]` one unread word.

## Clear text just before the cipher (image 077, right page; read by eye, not checked word for word)
"Mittlerweile flattiert man sich in Berlin, man werde dießseits auf der im Senatus Consilio gefaßten resolution, sonder
unbedingte restitution von Elbing keine mediation anzunehmen, nicht bestehen, weilen die Herren selbsten einige secrete
Nachricht von denen haben müssen, die hier unter dem Schein anderer Geschäfte zu negotiiren, und das Churf. interesse zu
observiren nicht unterlaßen,"

## Cipher passage, as sentences

> und [?derer] Confidence [...] mit dem Hofe nicht wenig suspect und de[m] Kayser[lichen] Envoyé gefährlich ist.

## English translation

> ... and whose dealings with the Court are highly suspect and dangerous to the Imperial envoy.

Whole sentence: in Berlin they flatter themselves that Sweden will not insist on the resolution of the Senatus
Consilium (to accept no mediation without the unconditional restitution of Elbing), because those gentlemen must have
secret news from people who, under cover of other business, negotiate here and watch over the Elector's interest; and
whose dealings with the [Polish] Court are highly suspect and dangerous to the Emperor's envoy.

## Word by word

| word | groups | status | why |
|---|---|---|---|
| und | 215 | sure | 215 = und in the table (word code; also glossed "und" in Wachschlager's letter of 1700, R0003744 image 083) |
| derer | 156 18 32 | probable | der-e-r decodes cleanly; "derer" as relative genitive plural (referring to "denen ...") is the probable sense |
| Confidence | 16 29 54 83 / 77 28 16 44 | sure | c-o-n-fi / de-n-c-e; the word runs across the line end |
| [...] | 10 112 | unresolved | 10 is a null in the original key ("Mutae ... 1 usque ad 13"; TABLE-C06 gave e), so the hole is the single group 112 (ne in both keys), which makes no word here; read as 12 (pass B), it would be a null too |
| mit | 3 108 60 | sure | mi-t; group 3 (outside the table, which starts at 10) taken as a null |
| dem | 77 27 | sure | de-m |
| Hofe | 94 82 | sure | ho-fe; 82 doubtful against 32 (= r), the sense wants fe |
| nicht | 196 | sure | word code |
| wenig | 137 113 21 | sure | we-ni-g |
| suspect | 130 3 59 117 16 34 | sure | su-[3 null]-s-pe-c-t |
| und | 215 | sure | word code |
| de[m] | 17 44 | restored | d-e; the m is missing (or e stands for "dem") |
| Kayser[lichen] | 316 | restored | 316 = KAYSER (name code); the ending is supplied by the sense |
| Envoyé | 294 | sure | 294 = ENVOYE (name code) |
| gefährlich | 21 18 19 14 22 32 103 42 48 | sure | g-e-f-a-h-r-li-c-h |
| ist | 49 33 60 | sure | i-s-t |

16 words: 12 sure, 1 probable, 2 restored, 1 unresolved. Read by sense (sure + probable + restored): 15 / 16 (94 %).
Sure only: 12 / 16 (75 %). About 90 letters of plaintext. Counted by the README word rule, with probable and restored
words as holes, it is 12 / 16 (75 %); the short-text floor (at most 2 holes under 40 cipher words) is not met either
(4 holes). The key test on it failed (see `README.md`). It is recorded as **read in part**, not as read.

Group 3 occurs twice, once inside a word (su-3-spect): it is a null, as the original key says (nulls 1-13).

**Original key (3 Dec 2026).** Mike German's transcription of the original key ("Clavis Positiva et Resolutiva mit Resident Dörfler", Riksarkivet, Chifferklaver vol. 3, III:20; `research/dudout_dorffler1773/original_key/key_original.json`) gives the same value as TABLE-C06 for all 45 groups of the passage that it values (36 distinct), and makes 3 (twice) and 10 nulls. No word of the reading changes; the counts are unchanged.
