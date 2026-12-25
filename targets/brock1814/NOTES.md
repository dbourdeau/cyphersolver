# brock1814 — L. F. Brock to Prince Christian Frederik, Hindsgavl, 10 January 1814 (catalogue 11407)

Status: read in part, open avenues (catalogue 11407; proposed 26 Dec 2026). Strict count: **89 of 102 cipher words sure
(87.3%)**, probable 12 (11.8%), unresolved 1 (1.0%). The key is the key of the time kept in the same file. **The one
pre-registered held-out measurement FAILED** (real 0.772, best of 200 controls 0.814); it was not repeated. No
`reading_review` yet: the README read-in-part tier needs one from someone other than the author, so until a reviewer
records it the folder is, on that rule, still *decoded, not read*, and the reading check in CI fails.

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
the archive's wrapper calls the reports "udechifrerede". DECODE, Tomokiyo, Lasry: nothing (catalogue vetting). The clear
copy on p. 29 is another letter (headquarters, 16 Jan 1814).

### Print search, 26 Dec 2026
**No printed text of this letter was found.** That is a statement about what was searched, not a claim of priority.
Searched: the full-text index of the Norwegian National Library (nb.no catalogue API) with phrases of the reading (none
found). Looked for Hindsgavl and Brock, and the passages read as OCR text where noted, in: J. Aall, *Erindringer*
(1844 pp. 355-358, 1859 p. 328); L. F. Brock, *Anmærkninger til Jacob Aalls Erindringer* (1882, whole);
C. Th. Sørensen, *Kampen om Norge i Aarene 1813 og 1814* (1871; vol. II, the pages on Brock's mission, December 1813
and to mid-January 1814); Yngvar Nielsen, *Aktstykker vedkommende Stormagternes Mission* (1895) and *Norge i 1814*
(1904); A. Faye, *Norge i 1814* (1863); L. S. Platou's notes for 1814 (1871); C. J. Anker, *Uddrag af diplomatiske
indberetninger* (1895); C. Flood, *Under Krigen* (1892, which quotes Brock's own later account of his stay at
Hindsgavl). Sørensen and Brock print that Christian Frederik sent Brock to the King on 26 December 1813 with proposals
partly in cipher, and that he reached Hindsgavl on 5 January; neither prints this letter.
Word hits only, text not read: Christian Frederik's diaries (1943, 1954), Linvald (1962), Mykland (1967), Varenius,
*Carl Johan och Danmark* (1938), *Historisk tidsskrift* (1901).
Not searched: British and Swedish printed collections (Castlereagh, Karl XIV Johan), the Christian Frederik-Carsten
Anker correspondence; digitalarkivet.no and danmarkshistorien.lex.dk (their robots rules bar this kind of agent);
tekster.kb.dk (connection reset).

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
- 25? (line 2) - read: 259, voided last letter; checked: image, decode; the stroke and the decode give "Co-ureer".
- 25? with a figure retraced in bold (line 3) - read: 253 (b, "blevet"); checked: image, decode; on the 26 Dec crop the figure looks more like a 9 than a 3, so the word stays probable.
- 307 (lines 4 and 7) - read: 307, last letter voided; checked: image, decode; the stroke runs under "07"; gives "komme", "mere".
- 332 (line 7) - read: 332; checked: image, decode; second figure retraced; the word stays unresolved (‹knusom›).
- 283 (line 7, before 272) - read: hver (probable); checked: image, decode; the first pass counted three strokes, the 26 Dec crop shows two joined by a pen drag, with which "hv" + "er" is exact. Not changed: left to the reviewer (the word would then be sure).
- 284 (line 8) - read: hvert (probable); checked: image, decode; four strokes read, the sense wants three letters fewer voided.
- 318 (line 8) - read: og (probable); checked: image, decode; the page shows 9 1 8.
- key entries 216-244 (names), 267-359 (several) - read: as in key.tsv; checked: image, decode; marked "?" in key.tsv; of these only 352 is used in a word counted sure ("villet").

## Remaining gaps
- ‹knusom› (296 313 332?) before [Prinds Regenten af England] - blocker: workable; no reading; a better image or a palaeographer on the three groups
- 12 probable words - blocker: workable; letter-level corrections or identifications, each justified in texts/words.tsv
- validation - blocker: workable; the one held-out test failed on its metric, a new test needs a fresh portion (another letter in the same key, if one exists)
- reading_review - blocker: workable; read by its author (model) and a blind second model; no person has read it

## Open avenues
- Look for another letter in the 200-361 key (same file or F/Fc/L0221) and run a new pre-registered test on it.
- A second transcription of the page by someone who has not seen the decode, above all lines 3, 7 and 8.
- Read the identification Veterstad = Wetterstedt against the Swedish side of the Kiel negotiations.

## Escalation
- [x] siblings: catalogue 11406 (reports of 9 and 10 Jan 1814 in the same file, four-digit code) is another system; read in targets/brock1814b with the codebook 4000-4592
- [x] clear-pages: the clear copy on p. 29 (16 Jan 1814) is another letter
- [x] known-keys: the key of the time on pp. 34-36 of the same file
- [x] print: Norwegian and Danish printed editions on 1814 searched 26 Dec 2026 (see Prior art): nothing for this letter
- [x] key-rebuild: n/a - the key of the time is in the same file; nothing to rebuild
- [x] retry: blind second reading of the decode by a second model; doubtful figures looked at again 26 Dec

## Credits
Daniel Bourdeau (lead, hunt of 21 Dec 2026); Arkivverket / Riksarkivet (document and key of the time); Brice Dudout with
Claude Opus 5.5 (transcription, protocol, reading); a Claude Sonnet agent as blind second reader; Claude Sonnet 5.6 (print
search and second look at the figures, 26 Dec 2026).
