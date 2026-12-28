# Runes, ogham and eastern manuscripts sweep (2026-12-27)

A search in print and in open databases for unread ciphertext of about 400 to 1400: rune ciphers, ogham ciphers, and
cipher notes in Syriac, Armenian, Georgian, Ethiopic, Arabic and Hebrew manuscripts. The rows are in
`candidates.json`, written by `scripts/make_candidates.py`. No reading was found. No images are kept here.

## Routes

| Route | What was seen |
|---|---|
| K. Jonas Nordby, *Lønnruner* (Oslo thesis, 2018, 400 pp., open PDF) | The chapters on the systems and most of the catalogue; drawings of the listed pieces |
| Scandinavian Runic-text Database through the K-samsoek service (CC0) | All 7,189 records; every record tagged or annotated as cipher runes |
| *Sveriges runinskrifter*, single-entry PDFs | Sö 93, Sö 151, Vg 19, Vg 208, Vg 226, and the other Swedish entries without a translation |
| *Runristade lösföremål från Sigtuna* (National Heritage Board, versions of 2025) | The online sheets, word search; 104 texts searched, Sl 62, 65, 76, 91 and 93 read |
| R. I. Page, *Runes and Runic Inscriptions* | Word search for cryptic and undeciphered texts |
| W. Wright's catalogues of Syriac manuscripts (London I-III, Cambridge I-II), Ethiopic (London), Armenian (Bodleian) | Machine text, searched for secret, cipher, cryptic, unknown characters and similar words |
| J. R. Russell on Armenian secret scripts | Searched for unread pieces; the cryptograms of the manuscript it treats have keys |
| DECODE and `known.py` | Every row; no hits except where stated |

## Tests

`scripts/runelm.py` builds a three-rune model from the database's transliterations and tries simple systems: shifts in
two rune orders, reversed rows, swapped rows, columns, rails, reversal. Each result is set against the same search on
shuffled copies of the text. `runetest2.py` adds a null rune, `wordtest.py` rearranges inside words. As a check, the
method reads the known cipher of the Kareby font (orklaski to thorbiarn) and a reversed test sentence.

| Text | Best result | Shuffled copies that do as well |
|---|---|---|
| N 352 Borgund, 13 runes | no words | 15% |
| Sö 93 Berga, 52 runes | no words | 4% (swapped rows), 15% (inside words) |
| Vg 19 Gösslunda, 38 runes | the text as it stands | 46% |
| Sl 91 side B, 9 runes | no words | 66% |
| Lövsund, 15 pairs of numbers | no words | 85% |
| Thames mount, 21 runes (Scandinavian model only) | no words | 46% |
| Narsaq side c, groups as row and number | k u R, then th th o or th th r | 16% give only valid pairs |

None of these is a reading.

A second test (`scripts/subst_test.py`, written by the coordinator) allows any substitution of the 16 runes, with a
five-rune model and the word division, read forwards, backwards and backwards inside words. Real epitaphs cut to the
same length and enciphered the same way serve as the positive control.

| Text | Best score | Real epitaphs: runes recovered, scores | Shuffled runes | Result |
|---|---|---|---|---|
| Sö 93 | -129 | 93-100%, -125 to -61 | -153 to -118 | substitution ruled out |
| Vg 19 | -89 | 83-100%, -87 to -43 | -96 to -80 | substitution ruled out |
| Ög 63 Vistena | -60 | 88-100% (one 52%), -66 to -35 | -77 to -58; 3 of 60 as good | no reading; unlikely, not excluded |

The figures move by a few points from run to run.

A third test (`scripts/nullsubst_test.py`) adds one null rune to the free substitution, trying each rune as the null.
Epitaphs enciphered that way, with about one null in five runes, come back 94-100% at the length of Sö 93 and 88-100% at
that of Vg 19, and the null is always found. Scores per rune: Sö 93 -1.82, epitaphs -1.61 to -0.77, 3 of 20 shuffled texts as
good; Vg 19 -1.64, epitaphs -1.73 to -0.92, 17 of 20 shuffled texts as good. No reading, and this system is unlikely for both.
Left are transposition across words, several null runes, or a mix, unless the stones are wordless.

The Thames mount was not tested this way: the project has no Old English corpus. The 27 shifts and the reversal in the
28-rune English order were read by eye and show no words.

## Finds

See `candidates.json`. The best rows are Sö 93 Berga and Vg 19 Gösslunda (whole monuments that their editors call
cipher), Sl 91 side B (complete, with the order to interpret it), N 352 Borgund (the same order, 13 runes), Narsaq side c, Andreas V and the Thames mount.

Bianchi 2010 and Barnes 2019 were not seen. Until they are checked, no row, and above all Sö 93, Vg 19 and Ög 63, should be
called unread in print.

## Doubtful, not rows

- Oxford, St John's College MS 17, f. 7v, ogham line in Byrhtferth's diagram: Sims-Williams reads *me fecit* by a shift
  of one letter; others doubt the letters themselves.
- Bryggen N B101, N B332, N B338, N B406, N B562; N 114 Torpo; N 132 Nore; N 147 Heddal; N 353 and N 360 Borgund; N 868
  Trondheim; N A42 Oslo: short, partly read, or letter play without a clear text.
- Sö 352 Linga, Sö 130 Hagstugan, Sö 170 Nälberga: a few cipher runes left over in epitaphs that are otherwise read.
- Kingittorsuaq (GR 1), six signs: famous and too short.
- Färlöv (DR NOR1998;21), three cipher runes, 750-900: too short.
- Solberga (Öl ATA6371/83), copper sheet with runes and cipher runes in five rows: no transliteration in print found.
- Krogsta (U 1125), side A, 6th to 7th century: Rundata says possibly secret writing; about six runes.
- Alsnö hus (U NOR1994;26A), bronze amulet: Rundata calls it nonsense, perhaps magic.
- Norum font (Bo NIYR5;222): five signs, probably ornament.
- U 298 Skånela, 27 runes: Brate thought of a cipher, the edition of *Upplands runinskrifter* sees a clumsy copy by
  someone who did not need runes for language. U 466 and U 483: the same disagreement.
- Sö 80, near Tumbo: Brate speaks of a cipher, but most runes are lost and he reads the rest as an epitaph.
- Vg 241, a wooden sliver from Lödöse, 11 runes: the edition tried simple ciphers without result and prefers magic.
- Sl 65 Sigtuna, liltththththththth...: Källström considers a cipher by repeated runes, as speculation. Too short.
- Sørup (DR 187): sometimes called a cipher, but Bianchi and Bæksted think it wordless.

## Excluded, and why

- Read: N B363, Sl 40, Sl 74, Sl 89 side a, Sl 95, Maeshowe 9, 15 and 20, Rotbrunna (U 1165), Kareby, and the coded
  epithets on the Södermanland stones Sö 112, 167, 367 and Fv1948;295.
- Modern: the twig runes at Brodgar and other Orkney sites.
- Number rows and stroke play without a text: Søllested, N A284, N 190 Storhedder, N 145.
- Ogham of the Annals of Inisfallen (year 1193): a readable Latin proverb. Pictish ogham: no argument for a cipher found.
- British Library Add. MSS 14471 and 21580 (Syriac, secret characters): already in the project's lead list. The task's
  Add. MS 14460 is a different book, dated 600, with no cipher note in Wright; the note of 615 is in Add. MS 14471.
- Syriac signatures in the alphabet of Bardesanes in Wright's catalogues: the ones checked are read by Wright.
- Armenian: the cryptograms of St Petersburg A 29 and of Matenadaran 3441, 3609 and 10853 have keys in the manuscripts.
- Irish: the coded names in Copenhagen NKS 261 b 4, f. 4v, have a tentative reading by Kobel; those in King's Inns MS 15
  are read.
- Already in the project's catalogue: the harp key Sl 76 (entry 3699) and the fever bone Sl 62. An earlier version of
  this list had Sl 76 as a find by mistake.
- Already in the project: the other Bryggen, Sigtuna, Oslo, Roskilde, Edeby, Hackness and Gol entries, and Artsvanik.

## Hosts

- `vhmml.org`: refuses ClaudeBot, ask HMML. `sinaimanuscripts.library.ucla.edu`: refuses ClaudeBot.
- Not used, robots.txt closes them: `runesdb.de`, `runer.ku.dk`, `urn.kb.se`, `norse.ulver.com`.
- Refused with 403: `syri.ac`, `pure.aber.ac.uk`, `matenadaran.am`, `banber.matenadaran.am`, `babel.hathitrust.org`; with
  429: `qalamos.net`; with 466: `arkiv.sigtunamuseum.se`. `uu.diva-portal.org` shows a bot check; `www.diva-portal.org` worked.
- `zenodo.org`: robots.txt answers 403 to a script; one record page was read before that was known. No files were taken.
- `archive.org`: worked for seven catalogue texts, then 403 on one lending-only book (Sanjian, Armenian manuscripts in the
  United States); stopped there.
- `arild-hauge.com`: the Nordby PDF was downloaded before the robots.txt rule reached this lane. The site has no robots.txt.

## What is left

- First: read Bianchi 2010 on the wordless stones and Barnes 2019 on the Manx inscriptions, Imer on Greenland, Moltke 1985.
- Transcribe Vg 208, Vg 226, N B41, N 548 and N 550 into one sign list and compare them.
- Transposition across words, several null runes, or a mix, on Sö 93 and Vg 19. One null rune was tried (see Tests).
- An Old English corpus and model for the Thames mount.
- Abrahamyan 1978 on Armenian secret writing, and Georgian, Ethiopic, Arabic and Hebrew colophons: only web searches were
  done, and they gave no unread cipher before 1400.
