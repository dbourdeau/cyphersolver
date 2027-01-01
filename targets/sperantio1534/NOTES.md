# System L: R9415 and the two ciphered letters of the Sperantio file, BayHStA KAA 4591 ff.248, 250–251, 260–261 (DECODE R9415, R9411, R9412)

Status: read (95.5% of cipher words over the three letters, 15 Oct 2026: R9415 95.8% by `r9415/count.py`; R9411 95.5%, R9412 95.3% by `measure.py`, 5 Oct 2026)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue entry 163, "Cornelio Sperantio to …, 2 ciphertexts". DECODE R9411 (f.248r–v, 2 pp. of cipher) and
R9412 (ff.250r–251r, 3 pp. of cipher, cover f.251v). Same key volume as `targets/kaa4591/` (catalogue 161) and
`targets/kaa4591b/` (catalogue 162).

**15 Oct 2026, one-key rule (George Lasry, 14 Oct 2026):** R9415 (ff.260–261, 18 April 1533, catalogue 162), the letter
for which this key (system L) was first rebuilt in `targets/kaa4591b/`, moved here with its files (`r9415/`), because
it is the same key: system L fits R9411 unchanged and the two keys agree sign for sign (below). Its companions in
catalogue 162 are different ciphers, each with its own page: R9403 in Łaski's System B
([`targets/kaa4591b/`](../kaa4591b/NOTES.md)) and R9414 in system G ([`targets/wardein1537/`](../wardein1537/NOTES.md)).
The R9415 reveal that stood on the kaa4591b page is kept as `r9415/reveal_r9415.json`.

Images: DECODE, login only. DECODE's rights line: "The image is not in the public domain. Publishing it is only
possible with the permission of the Archive"; no permission asked, so the JPEGs stay in the untracked `img/` and
the site page carries no image figures.

This folder merges two sessions of 22 Sept 2026 that worked on the target independently: one inside
`targets/kaa4591/r9411/` (now `r9411/` here: the gloss-based key, both readings, all passes on R9412), one as
`targets/sperantio1534/` (the identification with System L of R9415, a second full transcription and a word-fitting
reading). The first session's readings are the ones kept; the second is recorded as a control.

## What the two records are

DECODE has the direction wrong. The cover (f.251v) reads "Cornelio Sperantio etc. domino observandissimo":
Sperantio, the dukes' man at Buda, received the packet. Neither letter is his.

| Record | Folios | Date | Language | What | State |
|---|---|---|---|---|---|
| R9411 | 248r–248v | Buda, 6 Feb 1534 ("Bude sexta Februarii, anno etc. xxxiiii", in cipher, glossed) | Latin | King John (Zápolya) of Hungary to the dukes of Bavaria | **read**, 95.5% of cipher words (340/356) |
| R9412 | 250r–251r | Ofen (Buda), 8 Feb [1534] ("Datum Ofen, des achten Februarii") | German, Latin passages in clear | an agent at Buda to a duke of Bavaria | **read**, 95.3% of cipher words (546/573, supplies counted unread) |

The second session dated R9412 "22 December [1533]" from the "xxii Decembris" in line 1. That date belongs to
the earlier letter it repeats ("des xxii Decembris hab ich Eurn G. dergleichen newe zeittung geschriben"); the
letter's own date is at the foot, l.63–64.

## The cipher and key

Homophonic substitution on the graphic sign set of the volume (↓ ω π 4 8 ÿ …), no word division, clear Latin
passages left standing ("quod negocio", "Ceterum", "Misimus nunc", "Et primo", "Secundo", "Tertio", "Quarto",
"Sed tamen per maximos suos conatus…", "Tantum de isto negocio…").

R9411 carries a contemporary interlinear Latin decipherment over every cipher line (checked on the image,
f.248r). The key was fixed from it by constrained annealing (`r9411/solve.py`, `r9411/run7.txt`), then applied to
R9412 and refitted on German (`r9411/run_r9412_R6.txt`):
w/4 e, q n, v r, x/L s, 5 a, 3 u, y t, 7 m, m i, c c, 9 o, d l, 6 d, 8 n, D f, P z (up-arrow cross), b h
(lollipop), A b, K rr, S g/q, Y ll; polyphones π b/w/o, 4 e/i, ∃ d/ch, double stem H u/v/k/g; word and pair
signs 2o = et/und, oo = q(u), r+ = sch, ro = h, a+ = der; ‡ before :: is a paragraph null. Language decides the
pair signs (et in Latin, und in German).

This is the key the second session called **System L**, rebuilt in `targets/kaa4591b/` for R9415 (now `r9415/` here; 18 April 1533, King
John's side to the dukes): its values agree sign for sign on the common signs (w e, x s, 3 u, v r, y t, q n,
5 a, 7 m, 9 o, 8 n, d l, 6 d, D f, c c). The Sperantio file and R9415 are one correspondence, in one cipher.

## R9415 (ff.260–261), King John's side to the dukes, 18 April 1533 — read

Worked 21–22 Sept and 5 Oct 2026 in `targets/kaa4591b/` (catalogue 162); moved here 15 Oct 2026. Latin; clear
"Datum 18 Aprilis 33"; to "illustrissimi principes … fratres" (the dukes); the address (P4, clear) is to Aurelio
Augurelio, the dukes' agent. Signs look like the System A′ set of `targets/kaa4591/sysA`, but the values differ: the A′
key does not fit, nor does R9369 (Augurelio's 1531 key). Key rebuilt from the P1 l.3 gloss ("… incrementum"), then
annealing with the `la` model (`r9415/solve.py`, `anneal1/2.txt`) and a beam search (`r9415/beam.py`, `beam1.txt`);
final key `r9415/key.txt`. Six join nulls (ȣ/⊙) follow the clear passages. Reading: `r9415/reading.txt`; count
`r9415/count.txt` (count.py: 405 words, 17 unread or doubtful, 95.8%; 5 Oct: "in re", "omnia ea affirmavit" taken
where the decrypt spells them, "iure" and "hoc" rejected). `r9415/signstream.py` writes `r9415/signs.txt` (2,341 signs).

Content: Georgius, the dukes' servant, came back with three reasons for their urging concord at the diet of
Pressburg; thanks. The "enemy" king (Ferdinand) opened a treaty with King John while secretly suing the Sultan for
peace; the Sultan's own letters revealed it, so John recalled his orators and sent his governor to the Sultan at his
request. Ferdinand boasts of peace but does not know its terms; the dukes should not believe the rumour. The Turkish
envoy in Vienna: his speech made Ferdinand's orator in Turkey "his" orator.

## R9411 (f.248r–v), King John to the dukes of Bavaria, Buda 6 Feb 1534 — read

Reading: `r9411/reading_r9411.txt`. He will do whatever he can for the dukes, "fratres et amicos"; their request
must first go to "illustri domino regni nostri gubernatore" (Lodovico Gritti), expected shortly, rather than be
tried abruptly with the Turkish emperor; the news his adversaries spread is false. Through his captain and
councillor he has begun on the gold and silver mines, "quae res nobis vehementissime fuit cordi", and sends his
servant **Nicolaus Freiberger** to the dukes; he invites them to take on the labour and working of such mines,
asks for masters skilled in them, and asks for the Bavarian mining ordinance ("ordinacionem rerum montanarum")
by a sure messenger. "Datum ut supra."

## R9412 (ff.250r–251r), Ofen 8 Feb [1534] — read

Reading: `r9411/reading_r9412.txt`. Repeats news sent by an unsure messenger on 22 December: what the chancellor
Stephan Werbőczy obtained at the Porte. *Et primo*: an everlasting peace between Hungary and the Turk.
*Secundo*: towns and places to be handed over, "als nemlich Peterwardein … Titil, Salankamen". *Tertio*: the
quarrels over the kings' titles and the frontier towns. *Quarto*: the Sultan's letter; "Sed tamen per maximos
suos conatus nihil aliud impetrare potuit quam illud quod". Then plans against Siebenbürgen; the mines:
Fridrich Schmalcz, his factor at Nuremberg, "berckverstendig, zu Pest", "herr Caesar" at Vienna; a bishop's
greetings in clear Latin. The b/w and d/t pairs are not separated by the cipher (beczi = Werbeczi).

Outcome: **read**. Measured by `measure.py` (cipher words only; clear Latin/German passages and the clear date left out;
every supplied word, whole or partial, counted unread): R9411 340/356 (95.5%), R9412 546/573 (95.3%), total 886/929
(95.4%). The earlier figure (915/996, 92%) counted clear text and was not reproducible. Key recovered.

## The second session (control)

`transcription.txt` (4,745 signs, both letters), `key.txt` (System L seed), `dec.py`, `fit.py` (Viterbi fit of
corpus words to the sign stream), `fit248*.txt`, `fit250*.txt`, `reading248.txt`. It reached R9411 at 91% without
using the gloss, and R9412 as running German with local errors. Its hill-climbs (`solve.py`) failed twice. It
confirms the key independently of the gloss; its readings are superseded by `r9411/`.

## Verification 3, 23 Oct 2026

The v3 sweep flagged R9411 (0.455) and R9412 (0.40) on the explicit-hole measure. Both reading files give one
manuscript line per line with its number in front and words broken across lines, and the scorer counted every line
number as a hole. Joined into running text (`research/reading_audit/v3b_lines.py`): **R9411 0.71** on explicit holes
(0.452 plain, hole rate 0.078), resting on the letter's own interlinear decipherment; **R9412 0.648** (0.389 plain,
hole rate 0.106) with the `<...>` conjectures counted as holes, resting on the key alone. Both stay read; R9412 is
close to the bar.

## Verification v8, 23 Oct 2026

The translation wave could not translate R9411 and R9412 from `reading_r9411.txt` / `reading_r9412.txt` (line numbers
and line-end breaks scored as holes: 0.455, 0.40). Rescored as running text (`research/reading_audit/v3b_lines.py`),
now written as **`r9411/R9411_reading.md`** and **`r9411/R9412_reading.md`** with `reading` pointed at them: R9411
**0.71** on explicit holes, hole rate 0.078, sentences hold (grade A); R9412 **0.648** (0.642 with the clear Latin cut),
hole rate 0.106-0.114, **marginal**: the opening, QUARTO, the Schmalz passage and the close build sentences, TERTIO
(ll. 12-17) and ll. 31-41 do not (grade B). Both keep read.

## Remaining gaps

- R9412, 27 cipher words not read (after the 5 Oct check) - blocker: illegible; originally 31 words unread and 37 supplied: the second Danube fortress (l.10),
  "Caiianer" (l.44), the bishop (l.56), Schmalz's factor's name (l.51), the signature (l.65), about twenty single
  words at blotted signs. Three transcription passes, a 2.4x zoom pass on the names, a gap-level sign search
  (`r9411/gapfix.py`), two look-alike repairs (`confuse.py`) and two lexicon optimisers (`lexopt*.py`) were tried;
  the automated ones raise their objective while making the German worse and were rejected. A second, independent
  transcription (the control above) does not read these places either. Note (5 Oct): the full-resolution f.250r
  image is clean, so these are unresolved sign readings rather than lost ink; a fresh hand transcription of just
  these lines is the remaining move.
- R9411 13 short gaps - blocker: illegible; single words at blotted signs, and the captain's name on l.19, where
  the gloss is also faint.
- R9415 17 unread or doubtful words (listed in `r9415/count.txt`) - blocker: no-key-material; scattered, mostly one sign each; zoom pass 22 Sept and decrypt check 5 Oct 2026 done

## Escalation

- [x] siblings: R9415 (System L, first worked in kaa4591b, now in this entry) has the same key; System A′ letters R9408–R9413 used as parallel text
  for R9412 (they read worse, no help); R9413 key compared (16 signs agree, a different key).
- [x] clear-pages: R9411's own interlinear gloss gave the key; the only other gloss (f.251r) is the dating clause.
- [x] known-keys: System L (R9415) and System A′ (R9427 gloss key) tried; System L fits unchanged.
- [x] print: web search for KAA 4591 / Sperantio / Zápolya 1534 cipher letters, a printed Bavarian-Hungarian
  mining correspondence and Nicolaus Freiberger: no edition, no prior decipherment.
- [x] key-rebuild: constrained annealing from the gloss (Latin), refits on German (free, joint, seeded with
  ch/sch); hill-climbs from the System L seed (failed twice, seed kept).
- [x] retry: three transcription passes over R9412, gap-level sign search, look-alike repair, lexicon optimisers,
  an interpretive pass (84% → 89% → 95.0%), and an independent second transcription with a Viterbi word fit.
- [x] measure (5 Oct): every bracketed supply in R9412 checked against `r9411/run_r9412_final.txt`; nine the cipher
  spells itself were un-bracketed (see Steps). The [..] places were not re-transcribed in this pass.
- [x] retry (23 Oct 2026, v8): R9411/R9412 rescored as running text (0.71, 0.648); both keep read, R9412 marginal

## Steps

- 2026-09-22 (session A, in `targets/kaa4591/r9411/`): transcribed both letters from line crops; key from the R9411
  gloss; R9411 read 96%; R9412 84%, then five further passes to 95.0% (commits ddb522cd4 … b3f7649ea).
- 2026-09-22 (session B, as `targets/sperantio1534/`): System L of R9415 applied unchanged; full second transcription;
  hill-climbs failed; Viterbi word fit; R9411 91% (commit e65051696).
- 2026-09-22: the two merged here; R9412 redated to 8 Feb 1534; gloss on f.248r confirmed on the image.
- 2026-10-05: `measure.py` written (cipher words only). Strict re-count before any change: 875/929 (94.2%). Supplies
  in R9412 checked against the decrypt: l.1 genedigist, herr@n; l.17 ge@han and l.26 ge@hin = gethan; l.20
  gerev ter csnuzler = der canczler (2 slips, cf. l.5 caniwzler); l.25 anvimen = ankomen (v=k); l.28 vimen = komen;
  l.40 igvet = guet; l.47 er (was supplied as 'sich'); l.60 waesc = was es. Previous version kept as
  `r9411/reading_r9412_v1.txt`. After: 886/929 (95.4%), verdict read.
