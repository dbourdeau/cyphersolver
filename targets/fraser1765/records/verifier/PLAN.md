# Verification plan: Fraser to Gage, Illinois 1765, cipher postscript (gage.2137.041, images 29 and 30)

Verifier: AI agent (Opus), 17 Nov 2026. No person has checked this plan. One run only.

## 0. What I have seen before writing this plan
- The two page images only: `sources/raw/gage_papers_2026-11-17/gage.2137.041_img29_full.jpg`
  (sha256 d5a7be09...694b) and `sources/raw/fraser1765_2026-11-17/gage.2137.041_img30_full.jpg` (sha256 256776bf...c493),
  viewed whole at one third size. I have NOT decoded any word.
- The ordered grep of the solver's notes. It confirmed the key, and (unavoidably, the grep printed neighbouring lines)
  also showed me: (i) a one-sentence summary of the solver's reading (a first messenger nearly robbed of the letter;
  Sauteurs, "Pous" (Potawatomi) of St. Joseph and others came to the Illinois, got drunk and took all his men prisoner;
  he gave himself up to share their fate); (ii) per-letter attestation counts; (iii) a remark that cipher x is
  sometimes written like "ae", and that a capital Q is written like "L". This is contamination of my own eye, not of the
  helpers'. Guard: the helpers never see any of it, letters count only where the two blind helpers agree, the test is
  mechanical, and the word "Pous"/"Poux" has been kept OUT of my name list because I saw it there.
- The orchestrator's brief, which quotes Fraser's clear letter: "Sautons Pottawatamies & Chippawas".

## 1. Frozen key (from grep line 14-15 of NOTES_fraser1765.md, matches the brief)
Twelve reciprocal pairs, each letter stands for the other:
A-Q, B-W, C-G, D-X, E-V, F-Y, H-O, I-N, K-S, L-U, M-T, P-R. J and Z are outside the key.
Decoding is case-folded. A cipher letter outside the 24 (j, z, or anything unread) decodes to "?" and its word fails.
The key is tested unchanged.

## 2. Alphabet sheet (value-free with respect to the key)
- The cipher is written in ordinary-looking cursive letters. From the two cipher pages only, I cut 3 to 6 examples of
  each distinct letter shape, give each shape a neutral id (S01, S02, ...), and assign each shape the ordinary letter it
  resembles by comparison with other occurrences on the same pages (no use of the key or of any reading; no use of the
  solver's transcription). The sheet is saved as `sheet/alphabet_sheet.png` plus `sheet/SHEET.md` (ids, assigned
  letters, crop coordinates).
- `SHEET.md` lists confusable pairs observed in this hand, at least: e/o/u (open loops), g/q (descender form),
  n/u/m minims, r/v, c/e, h/k, b/l, i dot loss, long s against f, x against "ae". Helpers are told to mark these.
- Capitals are recorded as the capital letter seen; test is case-folded.

## 3. Line crops
- All cipher lines of image 29 and image 30 (not the endorsement on image 30, not the struck-out word on image 29,
  which is transcribed by helpers in braces but excluded from the test; the "K k" marks at the head of image 29 are
  transcribed but treated as a heading, outside the test).
- Each line cropped from the full-size image with margin, deskewed by a small rotation chosen to make the line level
  (search -3 to +3 degrees maximising row-profile sharpness), enlarged 3x, saved as `crops/p29_L01.png` etc.
  Every crop is opened once by me and compared with the page to confirm that no letters at the edges are lost; lines
  where descenders/ascenders of neighbours intrude are kept (helpers told to ignore intruding strokes).

## 4. Blind helpers
- Two fresh agents, Opus, medium effort, launched together, each with the same brief. They are given only the list of
  crop paths and the sheet path (sheet image + SHEET.md). They are told nothing about the key, the language of the plain
  text, the reading, the solver, or the subject.
- Each transcribes every line letter for letter, word breaks kept, case kept, punctuation kept, struck words in
  braces, and marks each doubtful letter as [x/y] (first choice first) or [?]. They write only
  `helpers/helperA.txt` / `helpers/helperB.txt` (one line per crop, prefixed with the crop id) inside my output folder;
  they must not write any file named REPORT.md.
- Agreement: lines aligned by crop id, words aligned by position after a character-level alignment of the line
  (difflib on the word lists when word counts differ). A letter is AGREED when both helpers give the same first-choice
  letter (case-folded) at that position. A WORD is TESTABLE only if both helpers give it the same length and every letter
  is agreed, i.e. the two first-choice readings are identical. Secondary (strict) count: also require that neither
  helper marked any letter of the word doubtful. The primary measure is the first; the strict one is reported beside it.
- The agreed transcription (testable words, others shown with disagreements) is "my transcription".

## 5. Test
- Decode each testable cipher word mechanically with the frozen key. No correction, no re-division of words.
- Word list (frozen in `scripts/wordlist.py`, sha256 recorded in HASHES.txt): 
  * one-letter words: a, i, o only; two-letter words: am an as at be by do go he if in is it me my no of oh on or so to
    up us we ye ah ho lo only;
  * three letters and more: `/usr/share/dict/words` (Webster's Second, 235,976 entries), plus a stem rule: a word is
    accepted if removing one of -s, -es, -ed, -d, -ing, -er, -ers, -ly, -n, -en, -ies/-ied (with y), with silent-e
    restoration and consonant doubling, leaves a listed word of at least three letters;
  * eighteenth-century spellings: shew shewn shewed shewing compleat publick musquet(s) chuse untill till sett
    waggon(s) connexion antient(s) onely allso allready alledge(d) staid oweing gaol tho thro altho recd recieved
    recieve recieving freind(s) beleive(d) cloathing cloaths hither thither whither whilst amongst ye yt wch ould
    expence(s) encrease(d) encamp(ed) indians savage(s) trader(s) peltry peltries pirogue(s) batteau(x) bateau(x)
    canoe(s) convoy detachment excellency hon honble humble obedient servt servant;
  * proper names: illinois illinoise illinoes ilinois ouabache wabache wabash ouabash croghan pontiac pondiac ponteack
    pontiack joseph st sauteurs sauteur saulteurs chippawas chippawa chippewas chippewa chipeways ottawas ottawa outawas
    outaouas ottawais potawatamies pottawatamies potawatomi poutouatamis pouteatamies pottawatimies puans miamis miami
    twightwees twightwee kickapous kickapoos kickapoo mascoutens mascoutins piankashaws piankeshaws weas ouiatanon(s)
    ouiatenon kaskaskias kaskaskia kaskaskies cahokias cahokia cahokies peorias peoria osages osage missouri missouris
    shawnees shawanese delawares delaware senecas mingoes wyandots hurons detroit vincennes vincent chartres fort pitt
    pittsburgh orleans new louisiana mississippi ohio natchez arkansas quebec canada montreal gage fraser frazer sinnott
    ross stirling mackintosh bradstreet farmar loftus kerlerec aubry dabbadie ange saint louis paincourt genevieve
    laclede pierre english french spanish britain british king.
  Calibration before the run, on 160 words of English I wrote myself under a random reciprocal key: true key 0.99,
  random keys mean 0.04, 99th percentile 0.15.
- Score = share of testable cipher words (heading and struck words excluded) whose mechanical decoding is in the list.
- Controls: 1,000 keys, each a random reciprocal pairing of the same 24 letters (seed 20261117), applied to the same
  testable words; report mean, 99th percentile, maximum, and how many reach the true key's score.
- Grammar count: the decoded text of all cipher words (testable or not, with "?" for non-testable letters shown) is cut
  into sentences at full stops, colons and long dashes on the page. A sentence counts as grammatical English only if
  (1) every one of its words is testable and decodes to a listed word, (2) it has a subject and a finite verb, and
  (3) it reads as English of the period without changing, adding, removing or reordering any letter or word (judged by
  me, the verifier, and the sentence written out). Report n grammatical of N sentences.

## 6. Outcome rules (decided now)
- VOID if fewer than 60 testable words, or if the control 99th percentile is 0.30 or more, or if a helper fails to
  return a full transcription of every crop.
- PASS if not void, score at least 0.85, and control 99th percentile under 0.30.
- MISS if not void and score under 0.85. A miss is reported as a miss; no second run, no change of key, list or rule.
- Secondary (strict-agreement) score is reported but does not decide the outcome.

## 7. Afterwards (only after the run is recorded)
Open the solver's notes and data; check its 47 corrections against my two helpers and the image; plan hygiene; reading
word by word; key attestation (each pair, each direction, in sure words only); context against the clear pages; prior
work searched and not searched. Verdict in NOTES_fraser1765_verify.md, register line, INDEX line.
