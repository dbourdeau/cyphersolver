# brock1814 — L. F. Brock to Prince Christian Frederik, Hindsgavl, 10 January 1814 (catalogue 11407)

Status: decoded, not read (no reading_review yet; on our count, read in part), not validated. 102 words, all in cipher: **sure 90 (88.2%)**, probable 11 (10.8%), unresolved 1
(1.0%); sure + probable 98.0%. The key is the key of the time kept in the same file; it was not rebuilt. The one
pre-registered held-out measurement FAILED (real 0.772, best of 200 controls 0.814): the metric was badly chosen (below).
No person has read it; no reading_review.

## Document
Riksarkivet (Oslo), RA-EA-5938 Christian Frederik, F/Fc/L0219/0009 ("Brev fra overadjutant Ludvig Frederik Brock til
Christian Frederik"), PDF p. 28 (Arkivportalen asset no-a1450-01000003176193, public download). One page headed
"Hindsgavl den 10de Januar 1814", a capital M in clear, eight lines of unbroken three-digit groups (230 groups), signed
Brock. Grey pencil ticks under lines 1-2 mark some group boundaries; no reading is written on the page. No image here:
Arkivverket shows no explicit reuse licence (as in targets/anker1814).

Lead: Daniel Bourdeau's hunt of 21 Dec 2026 (catalogue 11407), which also tried line 2 with the key ("har i dag bragt
depecher fra").

## Code and key
key.tsv: the key on PDF pp. 34-36 of the same file. 200-202 punctuation, 203-246 nomenclator (sovereigns, states,
ministers, generals: Bombelles, Alquier, Schimmelmann, Rosenkrantz, Anker, Collbjørnsen ...), 247-359 an alphabetical
syllabary (a, af, at ... ø, øster, øer), 360/361 cancel the one or two preceding groups. Rules at the foot of p. 36: a
stroke over the first (last) figure doubles the first (last) letter; strokes under the first (last) figure void that many
letters. The page uses them throughout: 293 with three strokes = in(gen), 284 with four = hvi(lken), 270 with three under
the first figure = (ell)er. A diaeresis over 275 (for) gives før, and over 350 (var) gives vær.

## Prior art
No target, PR, issue or lead for L0219/0009 or Hindsgavl (gh search, git grep of targets/ and research/, 22 Dec 2026);
the archive's wrapper calls the reports "udechifrerede". DECODE, Tomokiyo, Lasry: nothing (catalogue vetting). Not checked:
the Norwegian 1814 source editions (Yngvar Nielsen and others); the clear copy on p. 29 is another letter (headquarters,
16 Jan 1814), not this one.

## Protocol and measurement (frozen/)
- 05:50 key frozen (frozen/key.tsv); 05:51 protocol hashed (frozen/PREREG.md, French) with the scripts frozen/decode.py
  and frozen/measure.py; lines 1-4 had been decoded by hand before (as line 2 by the catalogue entry).
- 05:52 lines 5-8 transcribed from crops, frozen (frozen/holdout_lines5-8.txt), before any decoding.
- Metric fixed in advance: share of the decoded letters (syllabary codes only) covered by the best segmentation into words
  of 3+ letters from a Danish lexicon of the time (forms seen at least twice in C. J. Anker's edition of the Christian
  Frederik-Anker letters, Danmarks Breve); 200 controls = the syllabary values shuffled (seeds 1-200). Bar: >= 0.85 and
  >= best control + 0.30.
- Result (frozen/measure_result.txt): real 0.772, controls best 0.814, mean 0.651, margin -0.042. **Failed.** The lexicon
  lets shuffled syllables be covered two times in three, and a few scribal forms (naadigsta, varr, hviert) are not in it.
  No second measurement. Deviation: the hashes did not leave the machine before the measurement (no push or comment was
  allowed in this session); local SHA-256 and timestamps only.
- Second reader, blind: a Claude Sonnet agent got the decoded letter stream only (no reading, no image) and segmented it the
  same way everywhere, named "Veterstad" as Wetterstedt on its own, and could not read "knusom" either.

## Reading
texts/reading_da.md (Danish, marked), texts/translation_en.md, texts/words.tsv (every word: codes, status, reason).
Brock reports that no decisive answer has come; a Swedish courier brought despatches from Wetterstedt (the Swedish
negotiator at Kiel) and was not allowed to go on to Sweden; Brock will try to arrive first, so that the prince and Norway
learn of Sweden's triumph from the King and not from Sweden. He urges the prince to write to the Prince Regent of England
and the other courts, but to expect nothing from it: "it concerns all that is dear to every man, every child and every
woman". Four days before the Peace of Kiel (14 Jan 1814) ceded Norway to Sweden.

## Transcription doubts
- 25? in line 2 (7 or 9 under a stroke): read 259 (con, voided last letter: "Co-ureer"); checked on a 5x crop and in the decode.
- 253 in line 3: last figure retraced in bold, 3 (b, "blevet") read, 9 (con) possible; 5x crop; word counted probable.
- 307 in lines 4 and 7: the stroke is under the middle 0, taken as voiding the last letter (komme, mere); 3x crop.
- 332 in line 7: second figure retraced; the word around it (‹knusom›) is unresolved.
- Line 8: a lone 9 between 311 and 318 and a lone 3 between 352 and 311 cannot be grouped and are left out; 5x crops.
- Stroke counts: 283 (3 strokes, line 7) and 284 (4 strokes, line 8) give "her", "hviert"; the sense needs 2 and 5
  (hver, hvert): words counted probable.
- Key entries read with doubt: 216, 217, 218, 219, 222, 229, 235, 238, 239, 241, 244 (names), 267, 276, 289, 299, 328,
  329, 333, 341, 343, 352, 354, 355, 358, 359.

## Remaining gaps
- ‹knusom› (296 313 332?) before [Prinds Regenten af England] - blocker: workable; no reading; re-read the three groups on the original image
- 11 probable words - blocker: workable; letter-level corrections or identifications, each justified in words.tsv
- validation - blocker: workable; the one held-out test failed on its metric, a new test needs a fresh portion (another letter in the same key, if one exists in the file)
- reading_review - blocker: workable; read by its author (model) and a blind second model; no person has read it

## Escalation
- [x] siblings: catalogue 11406 (two reports of 9 and 10 Jan 1814 in the same file, four-digit code) is another system; the codebook 4000-4592 in RA-EA-5938 F/Fc/L0221/0003 (PDF pp. 61-64, see targets/anker1814) is a candidate key (its range fits; the first groups of 9 Jan, 4266 4431 4340, give J-Sa-Me), not tested further here
- [x] clear-pages: the clear copy on p. 29 (16 Jan 1814) is another letter
- [x] known-keys: the key of the time on pp. 34-36 of the same file
- [ ] print: Norwegian 1814 source editions not searched
- [x] key-rebuild: n/a - the key of the time is in the same file; nothing to rebuild
- [x] retry: blind second reading of the decode by a second model

## Credits
Daniel Bourdeau (lead, hunt of 21 Dec 2026); Arkivverket / Riksarkivet (document and key of the time); Brice Dudout with
Claude Opus 5.5 (transcription, protocol, reading); a Claude Sonnet agent as blind second reader.
