# Spanish word list in a private stroke alphabet, Philippine Insurgent Records, folder 33 item 9 (captured in Northern Luzon, February 1901)

Status: in progress (read in part; Andrew Beling, with AI agents, 26 Dec 2026). No page yet: the share is under 80% and
four points can still be worked from this folder, so not every gap is blocked from outside (write-up check, 26 Dec 2026):
(1) R11.11 *estigma* and R03.10 *conferir*, where the last two blind readers agree and only the merge code skipped them
(Method 8); (2) `{y}` as y (*hay, leyes, reyes*) and `{d}` as d (*dieta, duermen*), better than the values the climb left
unfixed; (3) `{r}` as a second t, which would give *estadista, austero, epitafio, prístinas*; (4) a rule for the writer's own
spellings on which the readers agree (*estigmatisar, descentralisación*). **148 of 211 entries (70.1%)** come out of the key as
exact Spanish dictionary headwords (strict count, first word of each entry, frozen before counting and checked twice by an
agent that did not build it). Without five entries that are only one or two letters (a, ca, go, do, la) it is 143 of 211
(67.8%). Over every word group on the page, `docs/_replay.py` measures **177 of 270 cipher words (65.6%)** read with the
declared two-valued signs (145 exact, 32 through m/u or p/f), one more as a marked emendation and 92 unread. A context test
settles **5 more entries** (153 of 211, 72.5%); they are a second figure and are not in the counts above. Short of the 95%
bar: of the 63 unread entries, 34 are lines on which careful blind readers still disagree on the National Archives film,
and 29 hold a sign without a settled value or a spelling of the writer's own. The blocker is a better image of the page.
Key state: recovered from the ciphertext alone. The common signs are fixed; `{r}` and five rare signs carry values the solve did
not fix, and 20 rare signs have no value (`key.tsv`).

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) ·
[English glosses](translation.md) · [replay adapter](replay.py) · [frozen files and scripts](work/README.md)

## Who read it before

Nobody, as far as we can find. An American clerk began a key on a separate sheet (frame 1051): Spanish capitals a to o
with a sign beside each, j and k left blank, the rest under a fold; no reading of any entry is written. Captain John R. M.
Taylor's typed subject index to the Insurgent Records (reel 2, page 54, "CODES") lists the item only as "33/9 a cipher".
No reading was found in print. The repository has no target from these records (pull requests, issues and `targets/`
searched for "Philippine", "Luzon", "Insurgent" and "M254", 26 Dec 2026; the only hit is an unrelated Chinese telegram,
wutingfang1909). Our key was found from the cipher alone and then compared with the clerk's: it agrees on 10 of his 12
legible letters (a c d e g h l m n o) and differs on b and f. The l counts only if his L-shaped sign is our tall stroke;
it looks more like the rare sign `{L}`, which has no value in our key (then 9 of 12).

## Document

- **Archive:** US National Archives, microfilm publication M254, *Philippine Insurgent Records, 1896-1901, With Associated
  Records of the U.S. War Department, 1900-1906*,
  Selected Documents, folder 33 ("Cipher for correspondence"), item 9. Reel 6 (file unit "Selected Documents: Folders 21
  thru 35", catalog NAID 673214034, https://catalog.archives.gov/id/673214034), frames 1051 (the clerk's key), 1052 and
  1054 (the list), 1053 (the newspaper backing), 1055-1056 (a notebook cover and a torn leaf). The frames are the
  catalogue's own uncaptioned TIFFs. No image or crop is copied here.
- **The sheets:** ruled notebook leaves, the entries in ink, one entry a line, in columns headed by a Latin capital: A, B,
  C, D, E (frame 1054, top sheet), M, N, O, P, Q, R, S (frame 1054, bottom sheet), F, H, Y (for I), G, L (frame 1052),
  with slips pasted below some columns that continue them (a second A, a V slip, a T slip, more C, D, E, M, P, R and Y).
  The leaves are pasted on newspaper. Column Q is not cipher: English number words spelled by ear in plain letters.
- **Stamps and marks (seen on the film):** "Dept. N. Luzon, Feb 15 1901" with a number 3094; "Insurgent Records, L.R. 265,
  Feb 20 1901"; War Department, Adjutant General's Office, 450033; "Encl. 8 a 9 0"; the folder number "33 9/5"; the pencil
  word "Cypher" on two slips.
- **Regions:** `work/blind/regions.tsv` gives the 27 regions (R01-R27) by frame and pixel box; `transcription.txt` names each
  entry region.line.

## How the cipher works

A private alphabet of strokes, bars and dots, one sign for one letter, with the gaps between words kept. Most signs are a
vertical stroke with marks: a bar on the left is a, two bars on the left d, a bar on the right n, two low bars on the right
b; dots alone are vowels (one dot e, two dots i); strokes alone count (one l, two m or u, three o); a stroke with a dot
above and below is r, three dots s, four dots h. A few signs are simply Latin letters (c, g, q, u, z, v). Two signs carry
two letters each: two plain strokes are m or u, and the F-shaped sign is p or f. The column letter gives the first letter
of most entries, and within a column the words are not in order.

One entry worked sign by sign, R03.12 in column C, signs `{c} III Ib {g} :I II . Ib {c} : aI`:

| sign | `{c}` | `III` | `Ib` | `{g}` | `:I` | `II` | `.` | `Ib` | `{c}` | `:` | `aI` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| letter | c | o | n | g | r | u (m or u) | e | n | c | i | a |

*congruencia*, "congruence". The next entries on the C slip are *congruamente*, *congruente*, *capcioso*, *coalición*,
*cercenar*.

## What was happening

- **Capture and routing (from the stamps):** the list reached the Department of Northern Luzon of the US Army on 15
  February 1901 and the Insurgent Records office in Manila on 20 February 1901 (L.R. 265). It sits in folder 33 with the
  insurgents' cipher material that the Army collected: the Tagalog pigpen alphabet "used in 1901" (33/7), the Katipunan
  alphabet (33/8), the letter-swap key of the revolutionary telegrams with a deciphered specimen (33/11), number tables
  (33/12), substitution alphabets received 23 March 1901 (33/13) and a code of General Artemio Ricarte (33/14). The
  Philippine-American War was then in its guerrilla phase; Northern Luzon was a main theatre.
- **The notebook (seen on the film):** the leaves are pasted on pages of a Spanish-language Manila newspaper of late July
  1900 (frame 1053: cables dated Hong Kong 23 July, "Manila, 23 de Julio de 1900", the programme of public celebrations
  for 28 and 29 July; frame 1052: advertisements, among them a Hong Kong bookseller's). The cover on frame 1055 bears the
  label of Kuenzle & Streiff, Manila ("Marca registrada"). So the list was written on or pasted up after late
  July 1900 and before February 1901.
- **What it is:** a study notebook of learned Spanish words, not a message. The read entries are words such as
  *abigarrado, argucias, apoteosis, crapuloso, demagogo, desinencia, execrar, extemporáneo, etnología, venalidad, coalición,
  tácitamente, nómada, mordaz, malrotar, politeísmo, inconcuso*; some carry a synonym (*acervo: montón*, *paganos:
  gentiles*, *gredoso: tierra*), one is marked "adj", and a few lines are sayings ("Cuando se va contra
  ca agena se pone en riesgo la propia", "... buena guerra ni mala paz"). Column Q counts in English by ear: "Oan tu, tri
  for, faip Seq, Seven eit, Leven tuel, tritin fortin".
- **Not known:** who wrote it, where exactly it was taken, and why a word list was kept in a private alphabet. The mix of
  a Spanish vocabulary and English numbers spelled by a Spanish ear suggests a Filipino who was studying both languages;
  that is our inference and nothing on the page names the writer.

## Method

All work was done on 25 and 26 Dec 2026 by AI agents run by Andrew Beling: the lead agent (Claude Opus 5.5), and separate
agents of the same family for each blind reading, the adjudication, the shape judgement and the three independent checks.
No person has read the signs. Files are in `work/` (`work/README.md`).

1. **Find.** Taylor's typed index (reel 2) led to folder 33 on reel 6; frames were fetched one at a time, 30 s apart, from
   the National Archives catalogue. A pilot on column C (read and decoded together, so not counted as a test) showed the
   list was Spanish.
2. **Two blind transcriptions** (T1, T2) of frames 1052 and 1054 at native resolution into sign codes, by agents given no
   key, no language and no decode (`work/blind/BRIEF.md`); frozen with SHA-256. They agreed on 84% of signs (1,767 of
   about 2,109; this figure was not rechecked).
3. **Adjudication on the image** by a third agent, without decoding: class rules (c/e/C one sign; the capped and 7-shaped
   strokes one sign; u against two separate strokes, F against two low bars, two/three/four dots kept apart; `{r}` left
   open) and every differing line settled (`work/blind/frozen/ADJ_classes.md`, `ADJ_settled.tsv`); frozen.
4. **Plan before decoding** (`work/decode/PLAN.md`, hashed, with two addenda hashed before each later step): runs, controls
   and pass marks (cipher-alone key against the clerk 10 of 12; 95% of entries read; 95% of column initials; shuffled keys
   under 10%).
5. **Plants first** (`work/decode/PLANTS.md`): a first naive solver (many-to-one) failed its plant (22 of 180 words) and
   was replaced. The cipher-alone solver `openfast.py` (one-to-one key, annealing on letter trigrams of the word list)
   recovered 23 of 23 signs on 180 planted clean words and 16 of 24 on 60 words with 10% of signs corrupted.
6. **Run 1, cipher alone** (`openfast.py`, no values given): the common signs, among them a e i o r n c m s t d p l g b u
   v h q z x f. Run 2 fixed the clerk's legible values and valued the rare signs by hill-climbing on dictionary hits; six
   restarts all scored the same, and five rare signs took different values in different restarts (`key.tsv`, "NOT FIXED").
   Readings then showed that two strokes serve for m and u (*guerra, buena, distinguir*) and the F-sign for p and f
   (*fustigar, floricultura*): run 3 key.
7. **Third blind reading** (T3) of the unread lines, merged only where T3 agreed with T1 or T2 (12 of 43 differing
   segments). **Independent cold check** (an agent that built none of it; `work/decode/COLDCHECK.md`): reproduced every
   hash, the decode, the shuffle null and the cipher-alone key; 11 of 11 sampled exact readings stand on the image. It found
   that one row is a pointer, not an entry (211, not 212), that the spelling-variant tier credited non-words and did not
   beat shuffled keys (**withdrawn**), and that the column-initial check is 131 of 142 (92.3%), not the 98 of 100 first
   reported. Corrected count: 145 of 211.
8. **Second image pass** (rule fixed in PLAN.md Addendum 2): two fresh blind readers (T4, T5) re-copied the 66 unread
   lines with marks for overlines and raised signs; a shape judge ruled `{r}` a separate sign from the capped stroke
   (moderate confidence) and `{L}` a separate sign from the tall stroke (high), so no class was merged
   (`work/blind/frozen/CL_classes2.md`). A segment was replaced only where T4 and T5 agreed: 14 of 51. Count: **148 of
   211**, key unchanged. Second cold check: `merge5.py` rebuilds `merged2.tsv` byte for byte; 148 reproduced twice; every
   taken segment a real T4 = T5 agreement. The code is stricter than the written rule: four places where T4 and T5 agree
   were skipped, two of which would add *conferir* and *estigma*; not counted.
9. **Controls:** 200 random permutations of the final key read at most 9 entries (median 2) against 148
   (`work/count.py <word list> shuffle`). How much the 148 owes to the choices the decoder is allowed: 146 with only the
   first alternative at each undecided place `[a|b]`; with that and one value each for `II` and `{F}`, 109 (u, p) to 118
   (m, p). Brice Dudout's own script gave 148, 146 and 109, and at most 3 for 200 permuted keys. Pass marks: cipher-alone key against the clerk, met on the cold
   checker's count (10 of 12), short (9) if his L is our `{L}`; shuffled keys,
   met; 95% read, not met; column initials 95%, not met (92.3%).
10. **Letter-model test** (`docs/_validate.py`, Spanish model, 1,284 read signs): "underdetermined". The reading beats
    random keys (z 4.4) and every key annealed onto shuffled text, but an annealer on the real text reaches a higher
    letter-model score than the reading: single dictionary words in a list are not prose, so this test neither confirms
    nor refutes; the dictionary-hit shuffles in step 9 are the control that applies.
11. **Known keys:** every other key in folder 33 was looked at on the film (frames 1017-1101): 33/1-33/4 (a consonant-shift
    cipher described in a letter, number and symbol keys, printed number tables, a sheet in crossed and barred signs),
    33/6 dots and dashes, 33/7 a pigpen grid, 33/8 the Katipunan letter swaps, 33/11 letter swaps, 33/12 number tables,
    33/13 Latin-letter substitution alphabets, 33/14 Ricarte's Latin-letter key: none is this stroke alphabet.

**Word list.** "Headword" means a word of `data/allwords.txt` from github.com/JorgeDuenasLerin/diccionario-espanol-txt
(93,937 lines drawn from the Real Academia Española dictionary; sha256 36c3ad15...45ee0), accents dropped, with simple
plural and feminine forms. It is not committed; `work/count.py` reruns the count from it.

**Doubts found while packaging (26 Dec 2026, not counted):** two rare letter-shaped signs read better with the letter they
look like than with the climb's value, which was not fixed by the score: `{y}` gives *hay* (R01.3), *leyes* and *reyes*
(R07.4, close to the saying "allá van leyes do quieren reyes") as y, against p in the frozen key; `{d}` gives *dieta*
(R19.3, as in "más cura la dieta que la lanceta") and *duermen* (R21.3) as d, against z. No counted entry rests on
either; the one read group that does, *lepes*, is shown as the emendation *le[y]es* and counted as marked, not read.
Likewise "ca" (R02.2) rests on a value the climb did not fix; *casa ajena* would fit the saying but needs two more signs.

## Second figure: entries settled by context

The strict count leads. These five entries stand in `reading.md` marked as doubtful and are not counted. How they were found: the image readings of every unread
entry were frozen first (`work/blind/frozen/image_allowed.tsv`: every reading any blind reader allowed), then each was looked
up with the signs one stroke away; an entry was settled only if exactly one headword resulted, with the column letter, and
it fell between its read neighbours (`work/decode/context.py`, `context_test.tsv`). The rule settled 10 of 63 (shuffled keys:
0). An agent that did not build it checked each one on the image (`work/decode/CONTEXTCHECK.md`) and kept **5**:

| entry | image reading | settled as | English | why it stands |
|---|---|---|---|---|
| R03.10 | coanerir | *conferir* | to confer, compare (the writer adds *cotejar*) | T4 reads the descending f-sign directly |
| R05.1 | estmltici? | *estulticia* | foolishness | three readers allow the reading |
| R09.5 | titanicml | *titánico* | titanic | one reader reads three strokes; three strokes are not excluded |
| R19.6 | mo?ccon | *mojicón* | punch; a kind of cake | two readers allow it |
| R22.1 | fanacia | *falacia* | fallacy | column F; tall stroke and a-sign, as two readers allow |

The other five do not hold on the image and stay unread: R09.3 *terrosa* (a sign dropped), R09.6 *teocracia* (a dot that
is not there), R17.1 *reacio* (the image has the h: *rehacio*), R19.1 *monoteísmo* (a stroke short), R24.12 *incuria* (the
image leans to two bars). With the five: 153 of 211 entries (72.5%). The strict count is unchanged.

## Transcription doubts

The film is high-contrast and blotted in places (regions R05, R11, R19, R24, R25); hairline joins, short caps and small
dots are where the blind readers part. Each doubt below (except R05.1) was looked at on the native TIFF by the adjudicator, the shape
judge or a cold checker, with the decode beside it, against the independent transcriptions T1-T5.

- `[Ib|X]` and the sign after it (R03.10) - read: *conferir*, marked as doubtful; checked: image, decode, transcription. T3 and T4 read the second sign as the descending f-sign, T1 and T2 as n, which gives *coanerir* or *connerir*, no word; not counted.
- last sign (R05.1) - read: *estulticia*, marked as doubtful; checked: decode, transcription. T2, T3 and T4 allow the a-sign, T1 and T5 have rare signs without a value; with u as the second value of II only the a-sign gives a word; the image was not looked at again; not counted.
- last three strokes (R09.5) - read: *titánico*, marked as doubtful; checked: image, decode, transcription. T5 reads three strokes together (o), the others two and one (*titanicml*, no word); three are not excluded on the film; not counted.
- signs 3 and 4 (R19.6) - read: *mojicón*, marked as doubtful; checked: image, decode, transcription. j is allowed by T2 and T3, i for the dotted sign by T3 and T5; on the film that sign looks more like another one, without which there is no word; not counted.
- sign 3 (R22.1) - read: *falacia*, marked as doubtful; checked: image, decode, transcription. T2 and T4 allow the tall stroke (l), T1 to T3 have other signs; n gives *fanacia*, or *panacia*, no word; not counted.
- `{r}`, a stroke whose top turns right (8 places: R05.9 twice, R06.1, R11.8, R12.4, R12.8, R15.1, R23.3) - read: `{r}`, a sign of its own; checked: image, decode, transcription. The shape judge found a flag on the right and nothing on the left in all eight, against a blunt cap reaching left in every `{T}` measured (moderate confidence). With t, four entries would read; not counted.
- `{L}`, a stem with a foot to the right (R26.1, R26.2) - read: `{L}`, not the tall stroke; checked: image, decode, transcription. High confidence; the sign has no value in the frozen key (see key.tsv).
- Two strokes joined at the foot against two strokes apart (`{u}` against `II`) - read: joined only where ink joins the feet, `[{u}|II]` where the flicks nearly meet; checked: image, decode, transcription. R12.3 (*mal ajeno* if the joined pair is m) stays unread.
- R13.1, first sign - read: `{F}`; checked: image, decode, transcription. A cold checker first read `Ib` (giving *nunca*) and at 8x found a short top bar that makes F defensible; the entry stays unread.
- R24.12, second sign - read: `[Ibb|{F}]`; checked: image, decode, transcription. Heavy and blotted, two projections on the right; *incuria* would need one bar.
- R10.1 and R23.2, a stroke with an overline (`I~`) - read: `I~`, no value; checked: image, decode, transcription. In R10.1 a tilde over n would give *desdeñar*; not counted.
- 31 places undecided between two signs - read: `[a|b]` in transcription.txt, likelier first; checked: image, decode, transcription. The decoder tries both; replay.py declares the second as a second value of that place.
- Runs of four plain strokes (R03.6, R03.7, R09.4, R11.2, R20.3) - read: `IIII`, split every way by the decoder; checked: image, decode, transcription. All five entries stay unread.

## Remaining gaps

What would settle them: for the lines marked needs-physical-access, a colour or greyscale scan of folder 33 item 9 in the
original records, which went back to the Philippines in 1958 and are held as the Philippine Revolutionary Records at the
National Library of the Philippines, or a fresh scan of NARA's master negative of M254 reel 6; for the signs without a
value, another text in this alphabet or that clearer image; for the writer's spellings, nothing short of a second copy.

- R01.1 *anatematisar* - blocker: needs-physical-access; blind readers disagree on the film. Near word: anatematisar, writer's s for z
- R01.10 *arequible* - blocker: needs-physical-access; blind readers disagree on the film. Near word: asequible needs s where the key gives r
- R02.4 *beca?a* - blocker: no-key-material; sign without a value: {B}
- R03.1 *clasicio* - blocker: needs-physical-access; blind readers disagree on the film. Near word: clásico (one sign extra)
- R03.6 *callllofo* - blocker: needs-physical-access; blind readers disagree on the film
- R03.7 *callllones* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: callones? (stroke run)
- R03.10 *coanerir* - blocker: needs-physical-access; disputed sign; settled by context (second figure)
- R04.3 *dicernir* - blocker: needs-physical-access; blind readers disagree on the film. Near word: dicernir for discernir
- R04.6 *descentralisacion* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: descentralisación, writer's s for z
- R04.11 *deaesnable* - blocker: needs-physical-access; blind readers disagree on the film
- R05.1 *estmltici?* - blocker: needs-physical-access; disputed sign; settled by context (second figure)
- R05.3 *estigmatisar* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: estigmatisar, writer's s for z
- R05.9 *esyadista* - blocker: no-key-material; sign {r} unsettled. Near word: estadista if {r} = t
- R05.10 *enteresa* - blocker: needs-physical-access; blind readers disagree on the film. Near word: entereza, writer's s for z
- R05.11 *efvilecec* - blocker: needs-physical-access; blind readers disagree on the film
- R06.1 *ausyero* - blocker: no-key-material; sign {r} unsettled. Near word: austero if {r} = t
- R06.6 *acciomatico* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: acciomático for axiomático
- R06.9 *aocinar* - blocker: needs-physical-access; blind readers disagree on the film
- R06.11 *acce?ion* - blocker: no-key-material; sign without a value: {c}~. Near word: accesión (overlined c)
- R06.15 *aiqmemmogia* - blocker: needs-physical-access; blind readers disagree on the film
- R09.3 *tecroso?* - blocker: no-key-material; sign without a value: T1Z9. Near word: terrosa (needs a dropped sign; the image shows III after s: terroso,a?)
- R09.4 *traslllltar* - blocker: needs-physical-access; blind readers disagree on the film. Near word: trasmutar (stroke run)
- R09.5 *titanicml* - blocker: needs-physical-access; disputed sign; settled by context (second figure)
- R09.6 *teociacia* - blocker: needs-physical-access; blind readers disagree on the film. Near word: teocracia (needs :I where the image shows .I)
- R10.1 *desdel?ar* - blocker: no-key-material; sign without a value: I~. Near word: desdeñar if the overline is a tilde
- R11.2 *entredillllml* - blocker: needs-physical-access; blind readers disagree on the film
- R11.5 *ece?tisismo* - blocker: no-key-material; sign without a value: {p}. Near word: escepticismo (writer's c for s)
- R11.6 *eceftico* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: eceftico (escéptico?)
- R11.8 *efiyafio* - blocker: no-key-material; sign {r} unsettled. Near word: epitafio if {r} = t
- R11.11 *esligma* - blocker: needs-physical-access; blind readers disagree on the film. Near word: estigma (T4 and T5 agree on {T}; not merged by the code)
- R12.3 *ual* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: mal ajeno ("ageno") if the joined two strokes are m
- R12.4 *uoyu* - blocker: no-key-material; sign {r} unsettled
- R13.1 *fmnca* - blocker: needs-physical-access; blind readers disagree on the film. Near word: nunca (proverb) if the first sign is Ib, not F
- R14.3 *omnimod?* - blocker: no-key-material; sign without a value: Z2. Near word: omnímodo, -a
- R14.8 *ostelesiblemente* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: ostensiblemente
- R15.1 *frisyinas* - blocker: no-key-material; sign {r} unsettled. Near word: prístinas if {r} = t
- R15.3 *fleades* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: pléyades (a sign short)
- R15.5 *ferifracear* - blocker: needs-physical-access; blind readers disagree on the film. Near word: perifracear (perifrasear), writer's c for s
- R15.7 *frobabilisimim* - blocker: needs-physical-access; blind readers disagree on the film. Near word: probabilísimo
- R17.1 *rehacio* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword. Near word: reacio (the image has the h: rehacio)
- R17.2 *reneazio* - blocker: no-key-material; readers agree; writer's spelling or slip, not a headword
- R17.9 *ramflona* - blocker: needs-physical-access; blind readers disagree on the film. Near word: ramplona (F read as p)
- R18.2 *sll* - blocker: needs-physical-access; blind readers disagree on the film. Near word: (ll: a digraph headword, not counted)
- R18.7 *smferreo* - blocker: needs-physical-access; blind readers disagree on the film
- R19.1 *mmnoteismo* - blocker: needs-physical-access; blind readers disagree on the film. Near word: monoteísmo (needs III where there are two strokes)
- R19.4 *alogigatul* - blocker: needs-physical-access; blind readers disagree on the film
- R19.5 *mlm?cgd?ga* - blocker: no-key-material; sign without a value: LD {n}
- R19.6 *mo?ccon* - blocker: needs-physical-access; disputed sign; settled by context (second figure)
- R20.1 *fmlcrlu* - blocker: needs-physical-access; blind readers disagree on the film
- R20.3 *folilllle* - blocker: needs-physical-access; blind readers disagree on the film
- R22.1 *fanacia* - blocker: needs-physical-access; disputed sign; settled by context (second figure)
- R22.4 *foitmna* - blocker: no-key-material; sign without a value: {A}
- R22.5 *fulsforecencia* - blocker: needs-physical-access; blind readers disagree on the film
- R23.2 *hmral?lua* - blocker: no-key-material; sign without a value: I~
- R23.6 *haerogeneo* - blocker: needs-physical-access; blind readers disagree on the film. Near word: heterogéneo (a sign misread)
- R24.1 *imqlisito* - blocker: needs-physical-access; blind readers disagree on the film
- R24.9 *?ilils* - blocker: no-key-material; sign without a value: {D}
- R24.10 *idiosincracia* - blocker: needs-physical-access; blind readers disagree on the film. Near word: idiosincracia (idiosincrasia), writer's c for s
- R24.12 *ibcmria* - blocker: needs-physical-access; blind readers disagree on the film. Near word: incuria (needs Ib where the image leans to two bars)
- R25.2 *gitaa* - blocker: no-key-material; sign without a value: T2Z4
- R26.1 *?mcmbracion* - blocker: no-key-material; sign without a value: {L}. Near word: lucubración if {L} = l
- R26.2 *?ares* - blocker: no-key-material; sign without a value: {L}. Near word: lares if {L} = l
- R27.1 *in?erir* - blocker: no-key-material; sign without a value: XD. Near word: inferir if XD = f; consecuencia in group 2
- Later word groups inside read entries: 29 unread (and 2 plain marks) - blocker: needs-physical-access; listed in
  `reading.md`, "Entry by entry"; same image dispute.

## Escalation

- [x] siblings: the whole of folder 33 (frames 1017-1101: cover list, items 33/1-33/14) and folder 461 item 4 seen on the
  film (frames 1017-1035 and 1074-1101 fetched for this and looked at on 26 Dec 2026). None is this alphabet: a letter describing a
  consonant-shift cipher (1018-1019), number and symbol keys and printed tables "Clave J, V, N" (1020-1030), a sheet of
  groups in crossed and barred signs with a figure table (33/4, 1034-1037), Ricarte's Latin-letter key with letters in it
  (1074-1081), and codes for ships, signals, ports and ordnance (1082-1101).
- [x] clear-pages: frames 1051-1056 of the item seen: the clerk's partial key (no reading), the newspaper backing, the
  notebook cover and a torn leaf; no clear version of the list.
- [x] known-keys: every key in folder 33 looked at (33/1-33/4, 33/6-33/8, 33/11-33/14; see Method 11): none fits; the
  clerk's sheet is the only key to this alphabet, and ours agrees with it on 10 of 12 legible letters.
- [x] print: Taylor's typed index (reel 2) and the repository searched; no reading in print found.
- [x] key-rebuild: key recovered from the cipher alone (run 1), extended by a climb (run 2) and by the readings (two
  two-valued signs, run 3); class questions put to a shape judge.
- [x] retry: every unread line re-copied blind twice more (T3; T4 and T5) and merged by fixed rules; context test run and
  checked; 63 entries remain, each with its blocker above.
