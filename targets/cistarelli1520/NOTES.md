# Alfonso Cistarelli to the Este, 1520: Eger to Cardinal Ippolito, 25 July (catalogue 158, DECODE R1137), and Kraków to Duke Alfonso I, 14 Oct (catalogue 846, Vestigia V1908) — NOTES

Key recovered in part from the ciphertext, R1137 P2 read in part (3 Dec 2026). Chimdindu Denalex Orakwue's steps-of-five table (issue #843, PR #847) gives a value
to 675 of 708 tokens; the only image does not settle the digits. Closed unread on 2 Oct 2026 before his key.
Written up in docs/cistarelli1520.html. 3 Dec 2026: R1137 P2 read in part on that table with Fable's values beyond it
(Brice Dudout, `dudout/fable-0312/`, PR #1212): 86 of 162 cipher words sure (53.1 %); the page was updated the same day (round 5, DECODE queue entry R1137 with the reading).

Split on 14 Oct 2026 from `caprile1519` under the one-key rule (George Lasry, 14 Oct 2026): one entry per key. The old
entry joined Cistarelli's letter with Giuliano Caprile's letters because they share an ASMo file (Ungheria b. 4) and the
mission. Cistarelli's two-digit figure cipher is its own system. Caprile's 1520–21 sign cipher is a different cipher,
with its own page ([`targets/caprile1520/`](../caprile1520/), docs/caprile1520.html), and so is his 1519 two-tier cipher
([`targets/caprile1519/`](../caprile1519/), docs/caprile1519.html). Shared material stays in `targets/caprile1519/`:
the DECODE record page `decode/rec1137.htm`, the Vestigia record `vestigia/v1904.json` and search
`vestigia/search_Cistarelli.json`, the annealers `anneal.py` and `fastanneal.py` (the scripts here import them from
there), `knownkeys.py r1137`, and the images (`img/IMG_R1137_*.png`, `img/v/v1904_*.jpg`, git-ignored, main checkout).

ASMo, Ambasciatori, Ungheria b. 4, Cistarelli = "b. 4/26", no. 3 (Vestigia 1904). DECODE R1137: "Partially decrypted",
4 images; P1 and P3 clear text, P4 address; the cipher is on P2.

## The cipher

Two-digit groups, mostly ending in 5 or 0 (25 95 70 15 80 55 …), with a few other signs (f, k, u, y), mixed with clear
text. No gloss. 584 numeric groups and 83 other signs in `r1137_transcription.txt` (one reader; group boundaries
inferred, no spaces).

## Prior work

None found: no decipherment, clear copy or gloss in the file, on Vestigia, on DECODE or in print (ASMo inventory;
Somogyi 2025 concerns Caprile's letters).

## What was tried

**Ciphertext-only anneal** (`../caprile1519/fastanneal.py`, `refine37*.py`, outputs `f37_*.txt`, `r37*.txt`) gives a
partly consistent key (e = 0, 25; a = 86, 80; o = 70, 10; i = 45; t = 95; r = 85, 84; s = 90, 15; n = 65, y; l = 55;
p = 75; u = 96; m = 60; d = 20; c = 30) and phrases such as "lettere per", "sempre", "presto", "saria meglio", "non se
poteria", "dua milla", "questi altri", "Antonio" (M). Not a reading. Against the same tokens shuffled: -2.69 vs -3.05 per
token, so there is language signal, but the output gives only fragments ('auan[ti]', 'edirit[o]').

**Known keys** (`../caprile1519/knownkeys.py r1137`): Caprile's 1520–21 key (caprile1520), the 1519 tables
(caprile1519), Bonzagni 1512–14, Sadoleto 1482 and Maffeo 1489 are sign alphabets; the DECODE harvest lists no
Este/ASMo key 1490–1550; no numeric key could be applied.

**Transcription check** (2 Oct 2026): a second reading of P2 L04-L07 against the image (autocontrast bands, native
resolution) disagrees with `r1137_transcription.txt` on 13 of 92 groups (8/9 as in 85/95, 4/9, 0/5/6, 80/86, and where
a group starts); the single "0"/"5" groups may be halves of groups.

**Crib test** (`r1137_crib.py`, `r1137_crib_out.txt`, ORDER 5, 20 restarts base, 4 windows x 3 restarts x 80k per word,
word-level segmentation rerank): cribs custode, agria, alfonso, debito, buda, episcopato give anneal gains -57 to -348
(mean -169), six control words -49 to -363 (mean -172); best word score is a control. No crib lands.

## V1908, Cistarelli (Kraków) to Duke Alfonso I, 14 Oct 1520 (catalogue 846), attempted 28 Oct 2026, not read

Pointed out by Brice Dudout (28 Oct 2026). ASMo Ungheria b. 4, Alfonso Cistarelli no. 7; Vestigia 1908 (DF 294963);
not on DECODE. The only image (`../caprile1519/img/v/v1908_1.jpg`) is a photograph of an old photocopy. Vestigia
gives the addressee as Alfonso I and the place as Kraków. The clear text agrees: the writer answers a letter "dela
Ex.tia vostra" about "la grave infirmità e disperata salute del mio Ill.mo S.re et patrone", reports "la morte del
sopraditto S. mio Ill.mo" (Cardinal Ippolito, d. 3 Sept 1520), and speaks of "la S.ma Regina" (Bona Sforza) and the King of Hungary and the bishopric
("episcopato") and castle of Eger. So the catalogue's "Eger, to Ippolito" is wrong on both counts.

Same cipher as R1137 (two-digit groups ending in 0 or 5, letter signs f k u y x h g m), so it joins this entry.
Transcription `v1908_transcription.txt`: line 7 (34 tokens, after "dala S.ma Regina", before "e sino questo") and the
end of line 27 (7 tokens). Lines 28-34, about six lines of cipher, are mostly lost in the photocopy's dark bands.

The R1137 anneal key on line 7 gives "adlmodegmo?racentogseti?tipodtare". A joint anneal of R1137 and V1908 gives
"adlmodelmoframentossediftiportare". These are fragments ("portare"), not a reading.

- 2026-10-28: V1908 joined; clear text read for context; line 7 transcribed; key applied, joint anneal; not read.

## Log

- 2026-09-21: DECODE and Vestigia records; subagent transcription of P2; ciphertext-only anneal (fragments).
- 2026-10-02: P1, P3, P4 viewed (clear text, address); known keys ruled out; anneal vs shuffled control; transcription
  spot-check (14 % disagreement); crib test negative.
- 2026-10-14: split from `caprile1519`; the R1137 files moved here; scripts import the annealers from `../caprile1519/`.

## Remaining gaps

- R1137 Cistarelli, 584 two-digit groups - blocker: needs-physical-access; the only image (DECODE, whole spread at 3240 px, digits about 25 px, faded) does not settle the digit readings: a second reading of P2 L04-L07 disagrees with `r1137_transcription.txt` on 13 of 92 groups (14 %), and the single "0"/"5" groups may be halves of groups; no key exists anywhere (series, archive, correspondent, decade); ciphertext-only anneal and crib placement do not separate cribs from controls; my judgement, not proven, is that transcription noise is what stops the solve, so a better photograph from ASMo (b. 4/26 no. 3) is the next step

- V1908 (14 Oct 1520), line 7 and about six cipher lines at the foot - blocker: needs-physical-access; the only online image is a photograph of an old photocopy and lines 28-34 are lost in its dark bands; Brice Dudout has asked ASMo for the original (28 Oct 2026); the R1137 anneal key gives fragments on the legible line
- R1137 P2, 59 probable words resting on Fable's values beyond the spine (84 = e, isolated 5 = i, gl = p, 97 = s, 99 = z, n = d, m = c, c = u) and on nine digit emendations not checked on the image - blocker: needs-physical-access; the only unseen cipher in the system, V1908 lines 28-32, is too faded to test the values on (two blind passes on the ASMo photograph agree on 0.742 of groups), and the emendations need a better image of R1137 P2

## Escalation

- [x] siblings: Vestigia search "Cistarelli" (20 records) opened; no other Cistarelli letter carries cipher or a decipherment; Caprile's letters in the same box use other ciphers
- [x] clear-pages: R1137 P1/P3 clear text, P4 address; none is a decipherment (2 Oct 2026)
- [x] known-keys: no numeric key of the series, archive (DECODE ASMo/Este 1490-1550: none), correspondent (Bonzagni 1512-14, Ippolito's Eger household) or decade (Sadoleto 1482, Maffeo 1489) exists, so none could be applied
- [x] print: ASMo inventory, Somogyi 2025: nothing on R1137
- [x] key-rebuild: ciphertext-only anneal with consensus fixing (`refine37*.py`): fragments only
- [x] siblings (28 Oct 2026): Vestigia V1908 (catalogue 846) is a second letter in this cipher, joined here; not on DECODE
- [x] retry: anneal rerun with a shuffled control and crib placement with controls (2 Oct 2026): no reading

## Contributed arithmetic key hypothesis

Chimdindu Denalex Orakwue's [step-of-five key](orakwue-step5/README.md) and [literal output](orakwue-step5/literal.txt) reproduce 675 assigned positions out of 708 on the two stored transcriptions. Several lines remain unread.

## Fuller reading on the step-of-five key (Brice Dudout, with Claude, 3 Dec 2026)

[`dudout/fable-0312/`](dudout/fable-0312/README.md) builds on Orakwue's spine and an independent reading by Fable
(Anthropic API, 11 Nov 2026, transcription only). R1137 P2: 86 of 162 cipher words sure (53.1 %, the README rule; 87 as contributed, circa moved to probable in
maintainer review, 3 Dec 2026), 145 sure + probable (89.5 %), 2 restored, 15 unresolved; read in part. Agrees with Orakwue on y = n, x = m, h = r,
u = l; reads 84 = e (Orakwue r) and the isolated 5 = i (spine a). Adds gl = p, 97 = s, 99 = z, n = d, m = c, c = u,
nine digit emendations by Fable (probable, not checked on the image) and a proposed transcription of V1908 lines 7
and 27 ("quello meglioramento che poti portare", "mando per"). Key not validated: V1908 lines 28-32 are too faded to
transcribe. The 15 unresolved words need a better image of R1137 P2.
