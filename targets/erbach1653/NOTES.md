# Erbach-Fürstenau to Ludwig VI, 1654-1670 (HStAD D 4 Nr. 248/3)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue no. 569. Count Georg Ernst zu Erbach (1629-1669) to Landgrave Ludwig VI of Hesse-Darmstadt, 39 letters,
"z.T. chiffrierte Briefe", alchemical matter (Dr Johann Tack). Hessisches Staatsarchiv Darmstadt, D 4 Nr. 248/3,
Arcinsys detail id v4503719, DDB item LU6DLFTL56RRNJ4YNHQMGDTPKEJFNC4G. Finding-aid date range 1654-1670.

**Result (27 Oct 2026): all three cipher letters deciphered.** The cipher is a letter-position book cipher: each
pair a,b is the b-th letter of line a of a rhymed German Lord's Prayer ("O Vatter aller frommen / geheiligt werd
dein nahm / las dein reich zu uns kommen / dein will der mach uns zahm / gib brod vergib die sund / kein args das
hertz entzunde / los uns aus aller nott"). The key verse was rebuilt from cribs taken from a contemporary Latin
outline of the long letter, filmed beside it. 610 pairs: 591 (96.9%) read as the key gives them, the other 19
are neighbouring-cell slips by the writer that the sense corrects; statistical validation passes.

## Sources and access

- Scans: 78 JPGs (3500 px, microfilm frames of open double pages), served openly by the archive at
  `https://digitalisate-he.arcinsys.de/hstad/d_4/248--3/hstad_d_4_nr_248--3_NNN.jpg` (licence CC BY / CC0 per
  the DDB EDM record). The Archivportal-D item page sits behind an Anubis bot check; the DDB API
  `https://api.deutsche-digitale-bibliothek.de/2/items/<id>/edm` lists the image URLs without it
  (`src/ddb_edm.xml`, `src/urls_248-3.txt`). Images in `img/` (git-ignored). Images 000-027 are film 1, 028-029
  film cards, 030-038 a second filming of 001-009, 039-077 the rest.
- Candidate key material fetched the same way into `key/` (git-ignored); neither is the key:
  - D 4 Nr. 141/2 (7 images): "Alphabete und Chiffren einer Geheimschrift" for Georg II and Cardinal Friedrich,
    1652 and 1658.
  - D 4 Nr. 239/1 (258 images, 000-107 viewed as contact sheets): Ludwig VI's "Notizen und verstreute
    Aktenstücke" Bd. 2. Images 008-011 hold a Thirty Years' War homophonic number table headed "Hamburg ..."
    (values 10-166 under a 24-letter alphabet) with a German letter deciphered above the line ("ambassadeur de
    France", "regimenter", "König") and code lists 135-242 (Embassadeur de ... a Hamburg, Minden, Salvius, armée
    de Weimar, Comte d'Eberstein, armée de Hesse, armée suédoise) and 157-230. That is 1640s Georg II material
    and belongs with the catalogue's Georg II entry, not here. 108-257 not viewed.

## Where the cipher is (survey, work/survey_A.md and survey_B.md)

Only three letters carry cipher, all from the 1666 series addressed "à Stokholm":
- 003 = 032: No. 1, Fürstenau 22 Mar 1666, two runs, 25 pairs (`ct_003.txt`).
- 006 = 035: No. 2, 27 Apr [1666], one run of 14 pairs (`ct_006.txt`).
- 004 = 033: undated two-page letter, 571 pairs (`ct_004.txt`), with the Latin outline slip.
Images 039-077 (Dec 1658 - Apr 1660 letters, mostly endorsed "an D. Tacken", and Ludwig's replies) have no cipher:
only an anagram signature ("J. Strenuus Segrego" = Georgius Ernestus), Ludwig's "Tuus Totus 666" (LUDOVICUS in
Roman numerals) and cover names in a 1654 allegory (Pan, Bacchus, Neptune, Diana). The finding aid's
"z.T. chiffrierte Briefe" refers to the three 1666 letters.

## The system and the key

Pairs written "a,b." inline in German or Latin text, words often closed by a vertical stroke "|". a = line of
the key verse (1-8), b = letter position in that line, counting letters only. Rows used: 1-19, 1-21, 1-23, 1-22,
2-18, 1-24, 1-18, and row 8 only at 8,1 (p) and 8,3 (x). The writer scans forward along a line (runs such as
1,10 1,11 1,12 or 3,20 3,22 3,23), so the same plaintext letter takes many cells: 123 distinct cells in 610
pairs.

`key.txt` holds the verse as rebuilt. Each row's spelling is fixed only where a cell is used; unused letters
come from the verse wording. Row 8 is known only as "p?x". The verse is a rhymed Lord's Prayer; no printed
source was found by web search (27 Oct), so its author is not identified.

## How it was deciphered (27 Oct 2026)

1. Transcribed letter 004 from rotated, enlarged crops (`work/p004/`), checked against the second filming (033).
2. A plain homophonic anneal on 124 cells (`solve.py`, Latin 5-gram) did not converge: about 4.6 tokens per cell.
3. The slip filmed beside 004 (`work/slip_004.png`) is a Latin outline of the letter in a contemporary hand:
   "Status turbulentus ...; Bell. Electorale; onerosa ... quotidie crescens; Regimen ... filii(?); pericula
   ..., tam ... subditorum quam ...; subditorum fiducia; divisio bonorum ...; defectus fidelitatis", and on the
   lower flap a near-verbatim gloss of the Hic quaeritur passage ("... salutem Ecclesiae subditorum ... sine
   laesione conscientiae et offensione Dei haec omnia possit deserere et mercenariorum directioni oves suas
   submittere ‡ ac sic periculis jamdum praevisis ...").
4. Cribs from it ("turbulentus", "defectus", "dominus cui deus salutem ecclesie", "conscientie et offensione
   dei", "mercenariorum", "oves suas", "periculis") gave about 80 cells (`key_cells.tsv`, `partial.py`). Letters
   in the same row began to spell words: row 4 "dein will ... uns", row 3 "las dein reich zu uns", row 7 "los uns
   aus aller not", row 1 "o vatter aller frommen". The rest of each row followed from the verse.
5. The whole text was deciphered with the verse key unchanged (`decode.py`). Of 80 crib cells, four disagreed
   with the verse, all crib guesses of mine ("ecclesie" is spelled with e, etc.).
6. Letters No. 1 and No. 2 deciphered with the same key.
7. Validation (`validation.tsv`, `docs/_validate.py`, Latin model): reading -2.390 per letter, random keys
   -4.598 (sd 0.206, z 10.7), shuffled refit -2.641 (max -2.589), verdict pass.

## The reading

`reading_004.md` (edition and translation), `reading_003_006.md`, raw output `decrypt_*.txt`, pair by pair in
`reading.tsv`. Letter 004 gives eight reasons why Erbach cannot leave his county and hand it to others: the
troubled state of the Empire, the electors' war nearby, his wife's illness, his brothers about to take up
government (by connivance and a dispensation of age) with youthful counsels, his subjects' trust in him, the
division of property with his brothers, and the councillors' want of loyalty; then asks whether a lord to whom
God entrusted church, subjects, house and wife may abandon them and "put his sheep under hirelings" (John 10:12).
No. 1 mentions "unsers vorhabens" and changes since; No. 2 says the division of property is due in May or June.

Letter 004 is undated. No. 2 (27 Apr 1666) says Erbach has already sent "meine rationes" by letter and hopes Ludwig
will find them "relevant genug" and not accuse him of inconstancy; with the shared cipher and subject (the division
of property) this makes 004 the reasons letter, written before 27 April 1666.

## Read share over cipher words only (16 Nov 2026)

README Conventions now measure the read bar over the words written in cipher only. In the readings the deciphered
text is in plain type and the clear frame in *italics*. The plain words were counted and the italics left out. Holes
were counted by words with the v2_score rules, one hole per word.

| letter | recorded | cipher words only | holes / words read | state |
|---|---|---|---|---|
| 004 | none (state read) | 0.914 | 11 / 117 | read -> read in part |
| No. 1 (003) | none | 1.0 | 0 / 3 | stays read |
| No. 2 (006) | none | 1.0 | 0 / 2 | stays read |

Letter 004 has 128 cipher words: 117 read and 11 holes. The eleven holes:

- four letters the writer left out: *folgende[n]*, *nich[t]*, *statu[s]*, *[ru]m*
- five places marked [X] (ink blot or deletion on the film): *co⟨n⟩[X]ventum*, *sche[X]rts[X]s*, *elector[X]um*, *fidelita[X]tis*, and the [X] after *fratribus*
- one word with both: *urs[X]ache[n]*
- the *[..]* before *itum* after *resolution*, where the reading supposes a lost syllable (ct_004.txt has no pair missing there)

The neighbouring-cell slips marked ⟨x⟩ count as read, as before. Letter 004 carried state read with no read_share,
and its whole reading body, clear frame included, was already 0.856. **The change of letter 004 to read in part,
and of the class from read to read in part, therefore comes from the read bar as it stood before 16 Nov 2026, not
from the cipher-words rule.** The pair count (591 of 610, 96.9%) is unchanged.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py erbach1653` apply key.txt to `ct_003.txt`, `ct_004.txt` and `ct_006.txt` with
decode.py's rule (pair a,b = letter b of key line a) and compare the output with `reading_004.md` and
`reading_003_006.md`, each letter as one run. Clear text is left out on both sides (the readings carry clear German
that the transcriptions shorten to "..."); [X] blots are holes on both sides; the reading's ⟨x⟩ slip marks count as
marked emendations. Of 610 pairs, 589 give the reading's letter, 19 differ with a mark and 2 sit under a blot. Over the
99 words of the reading in the cipher passages: 70 are the key's output (70.7%), 21 differ with a mark (the writer's
slips and dropped letters), 8 are unread (blots). The word share is low because one slip or one blot spoils a long
Latin word; per pair it is 96.6%. Before the marks, seven words differed with no mark: the ⟨x⟩ marks of
*consci⟨e⟩n⟨t⟩iam* and *consi⟨l⟩iis* stood beside the slips (the key gives *connciertiam*, *consrliis*), and
*mutatio⟨n⟩es* left the e (key *mutationns*) unmarked; the slip 2,12 r in *et* (key *rt*) had no mark; and *soll*,
*subditorum* and *befahren* carry a letter no pair gives (key *sol*, *subditorurum*, *befaren*). Three marks were
widened (*con⟨s⟩ci⟨ent⟩iam*, *cons⟨il⟩iis*, *mutatio⟨ne⟩s*), and *⟨e⟩t*, *so[ll]*, *subditoru[m]* and *befa[h]ren*
added, with ⟨ ⟩ used for the key slips as the reading's convention has it, so that they still count as read for the
read share; the three [ ] marks are writer's omissions and count as holes (letter 004: 14 of 128 cipher words, was 11).
No letter of the reading changed; a note in each reading file's conventions lists the marks. The replay now finds
every difference marked. Weakness: the key verse was rebuilt from this same text (cribs from the Latin outline), so
the replay checks consistency between key, transcription and reading, not the key independently.

## Second look at the scan (issue 2366, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared 39 coordinate pairs of runs a.1, a.2 and b.1 (HStAD D 4 Nr. 248/3, images 003/032 for No. 1 and 006/035 for No. 2) with the reconstructed prayer in `key.txt`; the two filmings show the same leaves. **None of his shape readings was checked against the film here**; `ct_003.txt`, `ct_006.txt` and the readings are unchanged. What the key and the transcription files let one verify:

- **a.2, pair 9: `3,5` for `7,5`.** He sees a wide top ending in a short curved return like the 3s of the adjacent `3,3`; the first digit of `7,3` in a.1 has a longer diagonal. By `key.txt`, line 3 (*las dein reich zu uns kommen*) gives `3,5` = e and line 7 (*los uns aus aller nott*) gives `7,5` = n, so `3,5` makes *mutationes* where the published run gives *mutationns*. The Key replay section above lists this word as *mutatio⟨ne⟩s* (a difference from the key, marked as the writer's slip), so the proposal would remove that slip. Proposal, not applied.
- **b.1, pair 1: `5,3` for `5,2`.** Line 5 (*gib brod vergib die sund*) gives `5,3` = b, so *bonorum* for *ionorum*; the header of `ct_006.txt` already mentions `5,3` (a miscount for 5,2). He sees the turned foot of the 3 of `4,3` farther along the line, against the low lateral stroke of the 2 of `7,2`. Proposal, not applied.
- **b.1, the doubtful pair: position 12, not 11.** He counts eleven pairs before the break (ending `2,5`) and the doubtful pair as the first of the next line, before `3,6 5,6`; he sees faint strokes and no large blot, first wrote `3,3` (s) and now leans to `3,7` (n; `key.txt` gives `3,7` = n), without excluding `7,7` (a) or settling *divisio* on shape. **Reproduced here:** `ct_006.txt` lists `5,2 5,6 4,4 7,2 6,6 7,4 1,16 4,1 4,3 1,2 2,5` and then `7,7?`, so the doubtful pair is the twelfth. The gap line below said "pair 11"; corrected to pair 12.
- a.1: `1,1` accepted at the crossing stroke of pair 8, `2,7` in pair 4 still gives i. a.2: first list had `4,3` at pair 4, now `1,3` (upright 1); the end of pair 8 at the margin is dark and `1,19` is used provisionally.

## Remaining gaps

- words in the clear German frame of the three letters (not cipher), marked [?] and [..] in clear_text.md - blocker: illegible; microfilm frame, Kurrent at about 25 px per line; the archive holds only this film
- pair 12 of letter No. 2 (read 7,7, sense needs an s; counted as pair 11 before 15 Dec 2026, but eleven pairs precede it in `ct_006.txt`) and the clause p1.11 "nich wie sche[X]rts[X]s" (blots in the manuscript) - blocker: illegible; ink blots over the cipher, same on both filmings
- letter 004: the places marked [X] in ct_004.txt inside the words co⟨n⟩[X]ventum (p1.05), urs[X]ache[n] (p1.10), elector[X]um (p1.19-20), fidelita[X]tis (p2.02) and after fratribus (p1.34): the transcription's mark for "ink blot or deliberate deletion covering one or more pairs" on the film (the overview of image 004 shows black blots on page 1); counted as holes in the read share - blocker: illegible; covered on the film from which ct_004.txt was transcribed

Not listed as open pieces, though counted as holes in the read share by the README rule: in letter 004 the words folgende[n] (p1.10), urs[X]ache[n] (p1.10), nich[t] (p1.11), statu[s] (p1.17) and [ru]m (p. 2) carry a letter for which ct_004.txt has no pair. The pairs run on there with no gap, divider or [X], and the reading marks these letters as ones the writer dropped. That is the transcription's evidence for a writer's omission; it was not re-checked on the film for this purpose. The piece before *itum* (p1.14) follows the writer's word divider "|" directly in ct_004.txt, with no pair between, so the transcription shows nothing missing there; the reading's [..] is the editor's guess that a syllable is lost. These words are otherwise read from the cipher.

## Escalation

- [x] siblings: all 78 images of the file surveyed; the two other cipher letters (Nos. 1 and 2) read with the
  same key
- [x] clear-pages: the Latin slip filmed with letter 004 is the contemporary outline; used as the crib
- [x] known-keys: Hesse-Darmstadt keys D 4 Nr. 141/2 (Georg II and Cardinal Friedrich, 1652/1658) and the 1640s
  number table in D 4 Nr. 239/1 checked; neither is this system
- [x] print: web searches (German and English) for an edition or study of the letters and for the verse: none
- [x] key-rebuild: key verse rebuilt from cribs and the rows' own text; every pair has a value
- [x] retry: every slip re-checked on the second filming (033, 032, 035); the 19 slips are listed in
  reading_004.md and reading_003_006.md

## Prior work

- 26 Oct 2026 web searches (German and English; Erbach, Ludwig VI, Tack, Geheimschrift, Chiffre, Alchemie): no
  edition, study or decipherment of these letters found. The catalogue's own check (known.py) found none.
- The slip shows the long letter was read, at least in outline, at the time. It gave the cribs.

## Log

- 26 Oct 2026: worktree off origin/main; scans and both key files downloaded; survey of all 78 images.
- 26-27 Oct 2026: 004 transcribed; anneal failed; slip cribs; key verse rebuilt; all three letters deciphered;
  validation pass.
