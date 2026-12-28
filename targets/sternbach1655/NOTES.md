# Sternbach and Vellingk, Swedish envoys in Transylvania, 1655-57: two number ciphers, glossed and bare despatch pages (Riksarkivet R0003531-R0003532)

Status: in progress (keys recovered from the interlinear glosses by the contributor; replayed here: system 2 held-out
page decoded at SM 0.91; system 2 is the Swedish chancery table of `adolfjohan1657`; the cipher passages of the bare pages
cut and counted, 162 of 215 cipher words read, 75.3%;
whether Szilágyi 1890-91 prints them not checked)

Stockholm, Riksarkivet, *Diplomatica Turcica, Diplomatica Transsylvanica*, SE/RA/2119/2119.5/2 (image series R0003531,
87 images) and SE/RA/2119/2119.5/3 (1656-1657, R0003532, 32 images; manifests `https://lbiiif.riksarkivet.se/arkis!R0003531/manifest`
and `.../arkis!R0003532/manifest`). Despatches of Henrich Coelestin von Sternbach and Gotthard
Vellingk (signing "Gotthard Velling"), Charles X Gustav's envoys to György II Rákóczi, Prince of Transylvania, 1655-57, German and Latin. No images
are published here; link the Riksarkivet viewer.

| system | dates | pages with interlinear gloss (CT) | bare pages (C) | cipher signs |
|---|---|---|---|---|
| 1: numbers 1-102 and signs (□, ⊕, △, Z, U ...); letters with a few syllables (cum, con) | 1655-56 | 18 in R0003531 | R0003531_00019; R0003532_00005-00009, 00011, 00012, 00014, 00016 | C pages: 2,868 (64 distinct), measured on `transcription_C_sys1.txt`; CT pages: 5,623 (his count, not in the deposit) |
| 2: numbers to 701, no signs; letters | Feb-Aug 1657 | R0003532_00022-00025 | R0003532_00026 (Sternbach, Padack 14/24 Aug 1657) | 914 (96 distinct as written, `#` and `?` forms kept), measured on `transcription_sys2.txt` |

Of the ten system 1 C pages, five are fair copies of glossed CT pages (R0003532_00005, 00006, 00007, 00014 at sign
similarity 0.91-0.94 with CT 23, 24, 25, 33; his overlap table); 00012 overlaps CT 30 at 0.65; R0003531_00019 and
R0003532_00008, 00009, 00011, 00016 have no CT counterpart (0.27-0.44). The pages are mostly clear German or Latin
with short cipher passages (words and phrases).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869553 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/sternbach1655/` (keys
`nyckel_sys1.tsv` and `nyckel_sys2.tsv`, corpus D of R0003532_00022-00026, the system 1 C-page decodes
`avkodade_C_sys1.json`, the overlap and statistics `analys_komplett.json`, the locked plan, `resultat.json`; SHA-256
list there). His PDF report and solvers were not kept or run. The target folder was made on 11 Dec 2026 (maintainer
replay of the issue #1314 deposits) from an own replay of his files.

## What the contributor reports (his figures)

- Two readers transcribed all 33 cipher pages (at least 95% agreement on 28; 57 disagreements on R0003532_00022-00026
  settled by a judge, corpus D).
- System 1: a key trained by monotone forward-backward EM on 16 CT pages decodes the held-out German page R0003531_00035
  (428 signs) at SM 0.7711 and the Latin page 00061 (556 signs) at 0.7541, against 20 frequency-matched null keys (max
  0.211, 0.230). A blind de17 substitution solve on 2,539 German signs gives 25 of 25 letter values as the EM key.
- System 2: a key trained on 00022, 00023, 00025 decodes the held-out 00024 at SM 0.8941 (null max 0.256).
- He decodes the bare pages: R0003532_00008, 00009, 00016 (de17 z = 10.1 and 14.5) and 00026 ("nicht so sehr wieder
  Pohlen ... als wieder den König in Ungarn").
- Priority: no hit in this repository or in DECODE (his check); Babinger (1937) and accounts of the Radnot treaty of 1656
  mention the embassy, no edition of the cipher.

## Own replay (11 Dec 2026, `replay/replay_sternbach.py`, output `replay/replay.out`)

- **System 2 holds.** His key on corpus D decodes held-out 00024 at SM 0.9135 against the glosses (his 0.8941; the
  difference is the handling of signs marked `#` or `?`); the training pages 0.8791, 0.8526, 0.9261. The decode reads as
  the Latin of the gloss (*porta legatus instructione ad principem missus polonia revocet in transylvania legatum ...*)
  with letter slips; word by word against the gloss, the misses are mostly where the gloss word sits on a different sign.
- **System 1: the held-out test cannot be replayed** from the deposit: his corpus D for the CT pages is not in it. His key
  applied to the cipher passages of the ten C pages gives his decodes in all 118 passages, sign for sign. The system is a
  letter substitution with a few homophones (two or three numbers for some letters; 37 e, 22 i, 14 n, 17 a, 13 u, 90 t, 44 r ...), a few syllable
  signs, and *c* written for *ch* (*gescickt*, *ostereic*, *nac polen*).
- **The bare pages cut into words and counted** (`reading_C_pages.txt`, `replay/count_reading.py`; only the pages with no
  CT counterpart, as he lists them, 00012 included): **215 cipher words, 58 holes, 157 read (73.0%)**. By page: 00019
  0 of 3 (*elmerderogeitz*, no sense); 00008 19 of 22; 00009 2 of 2; 00011 58 of 81; 00012 37 of 44; 00016 35 of 52;
  system 2 page 00026 6 of 11. The holes: letters missing or wrong (*crcouiensem*, *inem* for *finem*, *oederi* for
  *foederi*, *cesitudo*, *aette*, *antellen*), signs with no value (system 1: 5, 30, 74, Y; system 2: 47, 51, 68), the
  recurring *lut* (a sign group with no fitting value), and stretches with no sense (*bueberlassndn ueberlasss*,
  *geemiet*, *exasgaria*). Under the 95% bar: **read in part**.
- **00026 in context:** 47 stands where *r* is needed four times (*sehr*, *wieder* twice, *Ungarn*), 68 and 51 where *h*
  is needed (*sehr*, *Pohlen*), and 19, *ia* in his key from one training place, where *w* is needed (*wieder* twice).
  With those four values the two passages read "nicht so sehr wieder Pohlen ... als wieder den König in Ungarn", as he
  gives them. Values taken from context alone are holes by the read bar; a further page in system 2 would test them.
- **Transcription spot-check** (images at 1,400 px and crops): R0003532_00026 both cipher passages and R0003532_00009
  both passages agree with the corpus, except the third sign of *Ungarn* on 00026, which the image shows as 35 (key: *g*),
  not 36 (*n*): with 35 the word is *unga[47]n*.

## System 2 is the Swedish chancery table (28 Dec 2026, Andrew Sabo, issue #4575)

System 2 is the table of `targets/adolfjohan1657/key.tsv` (Prince Adolf Johan to De la Gardie, 1657-1658), a form of the Swedish
chancery alphabet of `targets/kock1655`. That key was built from other letters. Recounted here: 58 numbers stand in both keys and 50
have the same value; of the 49 that are not null in both, 41 agree. The best of 20,000 random pairings of the same values gives 8 letters
right. The nulls 27 and 109 are those of `adolfjohan1657`, not of `kock1655`.

- **Page 00026 is read.** The table gives the four values that were open here: 47 = r, 68 = h, 51 = null and 19 = w
  (`key_sys2_additions.tsv`). The two passages are *nicht so sehr wieder Polen ... als wieder den König in Ungarn*, 11 of 11 words
  (`replay/read_00026.py`). They are the words guessed from the context on 11 Dec, except *Polen* for *Pohlen*. *Ungarn* needs the third sign as 35,
  as the image shows it; with the 36 of corpus D the key gives *unnarn*.
- **Where the two keys differ** (4, 14, 19, 22, 57, 73, 87, 96) most values here come from one training place each. Only 19 was changed.
  4 and 14 are nulls here and f and q there; 4 stands four times in the glossed pages, always null.
- System 1 is another cipher and is not touched.

## Prior art and overlap

- This repository: no target or catalogue entry for R0003531-R0003532 or SE/RA/2119/2119.5/2-3. Lead 2243 (Rákóczi's
  sign-cipher postscripts to Charles X, 1657, SE/RA/2119/2119.5/4, R0003533, existing per Brice Dudout, 5 Nov 2026) is
  the neighbouring volume, not these despatches (INDEX note of 8 Dec 2026). Leads 2231 and 2490 (Rákóczi ciphers in
  MNL OL) are other material.
- Print: Szilágyi Sándor, *Erdély és az északkeleti háború* (2 vols, 1890-91) is on archive.org
  (`erdlysazsz01sziluoft`, `erdlysazsz02sziluoft`, found 11 Dec 2026), but its text and the Hungaricana copy are refused
  by this session's network: whether it prints any of the bare C passages, or decipherments of them, is not checked.
- DECODE: needs a login; not searched here (his check: no hit). Tomokiyo (cryptiana) and Lasry: not searched.

## Remaining gaps

- system 1 bare passages, 53 holes in 204 words - blocker: workable; unvalued signs 5, 30, 74, Y, misspelt or garbled
  stretches and *lut*; the CT pages give more training text (his CT corpus D is not in the deposit: transcribe or ask
  him), and Szilágyi may print the passages
- R0003531_00019 *elmerderogeitz* (15 signs, no sense) - blocker: workable; image not checked here
- system 1 held-out test (his 0.7711 / 0.7541) not replayed - blocker: workable; CT transcriptions not deposited
- Szilágyi 1890-91 and the Hungaricana copy - blocker: workable; refused by this session's network only (the archive.org
  text and library.hungaricana.hu are reachable from an ordinary connection)
- prior art in DECODE, Tomokiyo, Lasry - blocker: workable; DECODE needs a login, the other two not searched

## Escalation

- [ ] siblings: SE/RA/2119/2119.5/4 (R0003533, Rákóczi's letters, lead 2243) carries a different sign cipher; not
  compared with these keys. Other Sternbach or Vellingk despatches of 1655-57 outside 2119.5/2-3 not sought.
- [x] clear-pages: the interlinear glosses of the 22 CT pages are the training text of both keys (his alignment; system 2
  replayed here).
- [x] known-keys: system 2 is the chancery table of `adolfjohan1657` (28 Dec 2026, issue #4575); system 1 matches no key looked at so far.
- [ ] print: Szilágyi 1890-91 found on archive.org, text not reachable from this session.
- [x] key-rebuild: system 2, the four open values of 00026 from the chancery table (47 r, 68 h, 51 null, 19 w).
- [ ] retry: system 1 bare pages after more training text or the print check.

## Transcription doubts

- R0003532_00026, line H17, third sign of *Ungarn* - read: 36 in corpus D; checked: image (crop, 11 Dec 2026), shows 35
  (key *g*); kept as 36 in the corpus, read as 35 in `reading_C_pages.txt`
- R0003532_00026 first passage (H12-H13) and R0003532_00009 both passages - read: as in the corpora; checked: image,
  agree
- system 2 signs marked `#` (corpus D, e.g. `#84`, `#400`) - read: as in corpus D; not checked here; meaning of the mark
  not stated in the deposit
- the system 1 C passages other than 00009 - not checked here

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of the 33 cipher pages (two readers and a judge), both keys from
the glosses, the held-out tests and the blind control, the overlap analysis and the decodes of the bare pages. The
replay, the word division and count of the bare passages, the image check (35 for 36 on 00026) and the overlap and
print search were made here (Claude, AI agent, for the maintainer, 11 Dec 2026).
