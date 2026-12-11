# Vetting, dbourdeau (2026-12-05)

Run by dbourdeau's project session of 5 Dec 2026 (Claude Opus 5.5 subagent, batch geniza_other), following
`research/VET.md`. Leads: 3934, 3935, 3936, 3644, 2878, 2906. Result: **6 unvetted**, each naming its blocker. Nothing
promoted or closed; `leads.json` and `catalogue.json` untouched. Page images were kept in the session scratch folder,
not in the repository.

Open issues and PRs: the public GitHub search API returned 0 open items for each of the six ids (the `gh` CLI is not
installed in this checkout's shell). The follow-up searches on surnames (Laurens, Bourdieu, Montauti) hit the
unauthenticated rate limit and were not run.

## Per lead

| Lead | Document | Verdict | Why |
|---|---|---|---|
| 3934 | CUL T-S AS 205.41 (PGP 39839) | unvetted | Ruled table of Arabic letter groups; type of table not identified |
| 3935 | CUL T-S NS 322.97 | unvetted | Hebrew-letter cursive like the NS 70.1 cipher; not transcribed |
| 3936 | CUL T-S Misc.10.90 verso | unvetted | Three lines of Greek/Coptic-type letters in a magic recipe; not read |
| 3644 | Laurens to Bourdieu, 10 Aug 1782 (USC amerrevsc 2206) | unvetted | Papers of Henry Laurens vol. 15 not opened at the item |
| 2878 | Stanford M0320 Box 1 Folder 1 "Ciphers" | unvetted | Folder title only; keys or ciphertext unknown |
| 2906 | Dresden 11237 Loc. 10922/01 | unvetted | "Zettel mit Chiffren": text or alphabet unknown; not digitised |

### 3934 T-S AS 205.41

Recto viewed as three IIIF crops (1600 to 1800 px across from 2463 px native). It is a grid of ordinary Arabic-script letter pairs
and short groups in ruled cells with red ordinals. In the lower lines some plain Arabic words can be read (الله, لا). Verso
viewed at 1400 px. PGP (5 Dec): "Table of Arabic and Hebrew letters ... too complex for [a learning aid] ... Further
examination required", bibliography 0, scholarship page 404. The CUDL record has no description. Web searches on the
shelfmark and on Genizah letter tables (zairja, ilm al-huruf) turned up only PGP and Manchester Ar. 405, a ruled Arabic school table.
DECODE (Genizah, Geniza, Taylor-Schechter): 0. Cryptiana unsolved.htm and GL.htm: no Geniza hit. The evidence points to a table, which would make it not cipher, but
no one has named the table type, so the lead is left unvetted for a specialist.

### 3935 T-S NS 322.97

Recto viewed as 1800-px crops (5817 px native). About 19 lines of Hebrew-letter cursive. A few strings look like Hebrew words,
most do not. The facing page has four large lines. **New comparison:** T-S NS 70.1 verso (PGP 26158) is a Judaeo-Arabic letter
in a Hebrew-letter substitution. Gideon Bohak cracked it in 2025 and has not yet published it (Bohak, Zinger, Elbaum).
Seen side by side at 1400 px, the two leaves have the same look: Hebrew letters that make no words. That is a resemblance only;
nothing was transcribed. The Friedberg "Cryptic script" record needs an FGP login, which was not used. Web search on
the shelfmark found only the neighbouring PGP shelfmarks. Next step: transcribe the recto, compare its letter frequencies with
NS 70.1, and ask Bohak.

### 3936 T-S Misc.10.90 verso

Verso viewed at 900 px and as a 1800-px crop of the written band. Three lines (red, black, red), about 70 signs in all,
in letters of Greek or Coptic type. The recto is a Hebrew/Aramaic aggressive recipe with angel names. A string like this in
a Genizah magic recipe is usually voces magicae in a foreign alphabet, and that is not cipher. It is left unvetted only
because nobody has transliterated it. Web searches on the shelfmark and on Bohak's work on Greek in Genizah magic did not reach
this leaf. Bohak's 2007 article on Greek, Coptic and Jewish magic in the Genizah was not opened.

### 3644 Laurens to Bourdieu, 10 August 1782

**The USC host answered by script on 5 Dec 2026** (it did not on 20 Nov). Image 2204 info.json gives 2787 x 4344 px.
The page was viewed at 1000 px, plus a 1800-px crop of lines 9 to 22. Page 2 carries 12 numbers in clear English in the
order the lead gives (21, 19, 55, 57, 68, 36, 54, 23, 56, 19, 67, 20), with a quoted passage marked by inverted commas. One
interlinear insertion, "in my opinion", is plain English, and no number is glossed. Page 1 (image 2203) was fetched but
not checked for the lead's 29. Tomokiyo, frankli2.htm: one parenthesis citing the edition, pp. 526-528 (Laurens's cipher
survives only in his letters to Bourdieu; 45 = peace commission). GL.htm and unsolved.htm: no Laurens or Bourdieu hit. DECODE:
Bourdieu 0; Laurens only van de Spiegel rows. A web search found a Founders Online note citing *Laurens Papers* XV, 390 and 406-435
for Bourdieu. Those pages are where the 10 August letter would be printed or calendared, and they were not opened:
Google Books returned 429 and HathiTrust full-text search gave a Cloudflare challenge. Partial identifications (68, 36, 54, 23,
19) are already on record in `research/laurens_bourdieu_1782/`, so even with the edition cleared the honest verdict may
be `partly_read`, not `open`.

### 2878 Montauti "Ciphers" folder

OAC returned 429 to curl and to WebFetch on 5 Dec, so the finding aid was read through search-engine snippets. They say
"Ciphers, letters, official patents, documents, and one drawing collected by Montauti while special envoy", one linear
foot, acquired 1977 from Renzo Rizzi via W. P. Wreden. The folder title alone does not show ciphertext. Key material held
elsewhere: Penn's contemporary key, shelved with Ms. Codex 531, and the key rebuilt in `targets/montauti1692`
(Codex 533/534). DECODE: Montauti 0, Stanford 0. Cryptiana GL.htm: Tuscan hits are other Medici items only.

### 2906 Löwenburg file, Dresden

The archiv.sachsen.de record answered curl and was read in full. It gives provenance Geheime Kriegskanzlei, registry
Rep. Bb Loc. 39 No. 40, and the series "Strafanstalten sowie Festungs- und Baugefangene". It is not digitised, and the
only cipher line is "Zettel mit Chiffren". Three web searches (the arrest, the spy case, the shelfmark) found nothing on the
case. Anne-Simone Rous's work on encryption in Saxon records is the literature to check. DECODE: 0 for six terms.

## Routes

- Worked by curl: CUDL IIIF (images.lib.cam.ac.uk), PGP pages (geniza.princeton.edu/en/...), USC CONTENTdm IIIF
  (digital.tcl.sc.edu), archiv.sachsen.de, cryptiana.web.fc2.com over https.
- Blocked: OAC (429), Google Books (API quota 429; viewer redirect), HathiTrust full-text search (Cloudflare; needs Chrome),
  FGP (login, not used), GitHub search API (unauthenticated rate limit after six queries).

## What is left

3644: open *Papers of Henry Laurens* vol. 15 at pp. 390 and 406-435 (Chrome pass, or a library copy). 3935: transcribe
the leaf and compare it with NS 70.1, and ask Bohak. 3934 and 3936: a specialist to name the table and transliterate the
Greek-type lines. 2878 and 2906: a description or scan from Stanford and from Dresden.
