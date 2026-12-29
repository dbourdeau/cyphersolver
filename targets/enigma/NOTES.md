# "KR Blitz" Enigma message, OB Oberrhein IIa → OKW, 10 January 1945 (TARGETS.md no. 19)

Status: in progress (first pass interrupted 17 Sept 2026; status line restated 9 Dec 2026). Not deciphered: the Enigma I / UKW B search has covered 32 of 60 wheel orders with no German plaintext; the other orders, the left-wheel step and the other reflectors are not searched (see Remaining gaps and Escalation).

## Source

- Klaus Schmeh, *An unsolved Enigma message from the Second World War*, Klausis Krypto Kolumne / Cipherbrain,
  7 Jan 2019 (scienceblogs.de/klausis-krypto-kolumne/2019/01/07/…). Photo of the Funkspruch form supplied by
  Hauptmann Wolfgang Schmidt (Bundeswehr museum, Feldafing). Image: `files/2019/01/Enigma-Himmler.jpg` (1200 × 1683).
- Listed again in Schmeh's *Ungelöste Verschlüsselungen aus dem Zweiten Weltkrieg (2)*, 4 Feb 2021 (item 7; comments
  discuss authenticity: Fraktur form, "HOKW" = Hauptquartier OKW; Michael Hörenberg: "the source is reliable").
- Tomokiyo, unsolved.htm, section "Another Enigma Message (1945)".
- **Fränz Friederes, *Breaking Enigma Ciphertext in 2023* (bachelor thesis, ciphereditor.com archive), §5.3 "Attacking
  a hard nut"**: attacked this message with his open-source tool *bomm* (github.com/ffraenz/bomm). Searched Enigma I
  with UKW-B (60 wheel orders × 26³ positions × 26 right-ring settings = 27,418,560 locations, "E-Stecker" 26 starts,
  IC then Sinkov trigram at 7 plugs), and also UKW-A, UKW-C, "Zagreb Delta", "Spanish Enigma", Enigma S
  "Sondermaschine", B 207. Best scores all lie together (−8.46 … −8.58 per trigram), i.e. **nothing found**. He did
  not enumerate the middle ring (left-wheel step, ~15 % chance) and treated all 97 letters as ciphertext.

## The form (read from the photo at glyph level, 16 Sept 2026)

Header (form 209, Hugo Hönicke Berlin): Fernspruch / Fernschreiben / Funkspruch / Blinkspruch (Fernspruch struck).
Nachr. Stelle "Karpathen" / Nafü; Nr. 110 struck → 86; Vermerke: Geh. Kdos; Befördert an HOKW 10.1.45 2306 durch Ro.,
Rolle 2783; "Ang. 22.30 von Abt. Karp. Lehr(?)"; "Verschlüsselt 10.1 / 22.45 Schlüsselstelle Karpathen: No 86 gKdos",
signature. Abgang Tag 10.1.45 Zeit 2003; Dringlichkeit **KR-Blitz**. An: Oberkdo. der Wehrmacht Abt. P I / Nafü / So.St.
Absendende Stelle: O.B. Oberrhein IIa.

Text line 1: `2003 - 97 - hiq rst -` = time, letter count, **Grundstellung HIQ, enciphered message key RST**
(Heer/Luftwaffe indicator procedure from 1940). The first letter of the indicator is h, not b (same glyph as in
hitlu, aheef); Dan Girard's "BIQ" is a misreading.

Ciphertext (97 letters, 19 groups + 2):

```
HITLU TSUNQ RTLIA BFTQR
NUWLQ VNITR SETNQ IPKLM
AHEEF DCABC UWORU BSWYA
BGGFD TXCBX DVDUC EZGFB
KYILX OWNPQ RTUVS WM
```

Doubtful glyphs (zoomed crops in the session scratch): group 4 ends in **r** (Michael BGNC read s; the r matches the r
of rtlia/vnitr, the s of setnq is a tall cursive s); group 7 is set**n**q (BGNC: v; the n has two arches like vnitr);
group 12 ends in **a** (Girard x, Friederes r; the x's of txcbx/kyilx are open crosses, this is a closed a-bowl);
group 18 begins **ow** (Bean/Michael "a", Michael "h", Friederes "ah": the first glyph is an o with a hook, the second
a w with a leading loop; genuinely ambiguous). Readings differ from Friederes' (`sctnq`, `bswyr`, `ahnpq`) in 4 letters;
1-3 garbles do not stop the trigram method (Ostwald & Weierud 2017).

**Kenngruppe question.** Ostwald & Weierud (2017, citing Rijmenants 2010 p. 331): the Army dropped the discriminant
group on 1 Sept 1943. Verified here on the Huppenkothen message of 9 Apr 1945 (KL-Maschinenschlüssel, key published
by Sullivan & Weierud): with UKW B, wheels I II III, rings XJE, stecker AM BF CD EK HQ IO LV NT SY WZ, start GLB
(= KHR deciphered at UFC), decrypting from the **first** group BUQVG gives `XGEHEIMXSSXGRUFXGLUECKSX…`. So in 1945 SS/Army
traffic the first group is ciphertext: **all 97 letters are ciphertext**, as Friederes assumed. The 92-letter reading
(HITLU as Kenngruppe) is kept only as a low-prior variant.

## Method (targets/enigma/ directory)

- `enigma_core.py` reference machine (verified on the Huppenkothen key, indicator KHR@UFC → GLB).
- `solver.py` scrambler tables T[l,m,r] per wheel order (rings at A, core positions), stepping model with i0 = index of
  the first middle-wheel step (1..26 ≡ right ring) and optional left-wheel double step at the k-th middle step;
  IC / bigram / trigram scoring; hill climb over plugboard moves (add, remove, re-pair; Sullivan-Weierud cases).
- `climb2.py` configurable climb (phase schedule); `sa.py` simulated annealing; `run_all.py` production driver
  (numba, 20 threads, per-order top-K saved to `results/<tag>/`). `run_main97.cmd` launches the resumable
  `main97` pass under `pythonw.exe`; output without a console is appended to `results/main97/stdout_w.txt`.
- `lm_build.py`: trigram/bigram/monogram log-probabilities = Sullivan & Weierud's raw 1941 Enigma-decrypt trigram counts
  (17,694, from bomm) + the 1945 KL plaintexts, blended 2:1 with 2.7 M trigrams of Gutenberg German converted to Enigma
  conventions (ae oe ue sz, ch/ck → q, punctuation → x, digits spelled).

### Calibration (real 1945 ciphertext, first 97 letters of Huppenkothen parts 1-3, known key)

- At the true location the 26 E-Stecker climbs (IC → bigram at 4 plugs → trigram at 8) recover the full plugboard
  from 15, 2 and 9 of the 26 starts; score −752 / −703 / −729 against a best wrong location of −899 over a whole
  wheel order (17,576 locations): the true key stands out clearly **if** a climb reaches it.
- Broader control set (3 real + 40 synthetic 97-letter texts, random 10-plug keys): 26 E-starts solve 29/43 (67 %);
  + 25 N-starts 32/43; + 10 perturbation restarts (ILS) 35/43 (81 %); + X-starts and 20 ILS 37/43 (86 %).
  Steepest ascent, monogram or bigram first phases, trigram-only, and SA (20k–100k steps) are no better and
  correlate in their failures. Cost: 0.73 ms per climb; 26 E-starts ≈ 19 ms, E+N+ILS10 ≈ 43 ms per location.
- **The failures are informational, not algorithmic**: the six controls that resist everything have plaintext IC
  0.051–0.064 (easy ones 0.08–0.09); given 3–4 of their 10 true plugs the trigram climb still fails most of the time,
  given 6 it succeeds 50–90 %. At 97 letters a low-IC plaintext sits at the edge of the unicity region for this
  attack, which is presumably why Ostwald/Weierud, Hörenberg/Girard and Friederes all came back empty.
- Wrong middle-step index: with i0 off by ±1 the true position still yields the full plugboard in ~70 % of controls,
  off by ±2 much less; so all 26 i0 values are enumerated (no thinning).

## Runs

| tag | hypothesis | locations | pipeline | status |
|---|---|---|---|---|
| main97 | Enigma I, UKW B, 97 letters, no left step | 60 × 17,576 × 26 = 27.4 M | E+N starts (51 climbs) + ILS 10 | 32/60 wheel orders complete; interrupted 17 Sept 2026, no convincing plaintext |

## Indicator check (`analyze.py`)

A candidate (order, cores l m r at letter 0, i0) fixes the right ring: the window before keypress i0 shows the notch
letter, so ring_r = notch − i0 + 1 − r. The message key P is (l + ring_l, m + ring_m, window_r − 1). Requirement:
deciphering RST at Grundstellung HIQ with the candidate's plugboard and rings gives P, for some of the 676
(ring_l, ring_m). Validated on Huppenkothen parts 1–3: each returns exactly the published rings XJE and message keys
GLB / XSP / BHO. A random candidate passes with probability ≈ 1/26.

## Context

"Karpathen" (Nachrichtenstelle / F.S.T. Karpathen on the form) was a train standing next to Himmler's special train
"Steiermark" at Triberg, used as his command post as OB Oberrhein; on 3 Jan 1945 Fernschreiben Nr. 244 went from
"F.S.T. Karpathen" to the Fernschreibstelle H.Gr. Oberrhein (Die Ortenau 79, 1999, p. 660, footnotes). The message
therefore left Himmler's own headquarters train and was relayed by teleprinter (Rolle 2783) to the OKW headquarters.

## Open / to do
- Left-wheel step variants (kleft 0..3), the 92-letter variant, UKW C: later passes if main97 is empty.
- Historical: the recipient's copy (OKW) or the sender's file (BA-MA RH 19 XIV, OB Oberrhein) could hold the clear text;
  "Karpathen" was the cover name of the signals station of Himmler's headquarters (his command train / Triberg).

## 28 Oct 2026: issue #182 (AyushAg1002), alphabet-sequence bias

The 97 letters contain 15 pairs of consecutive alphabet letters (HI, QR, AB, QR, RS, KL, LM, EF, AB, BC, AB, PQ, QR,
TU, UV); a random text gives 3.7. Recounted here: 15 (14-15 under the other readings of the doubtful glyphs), shuffle
test p about 5e-06, uniform-letter test p about 1e-05. The count itself holds; his reading (human-made letters, not
Enigma) is an inference, and his 17 controls were not re-run. Possible explanations still to separate: a hand-made
or tampered form, a copying habit in the transcription, or a non-Enigma system. Worth checking on the form image.

**27 Dec 2026, issue #182, Krzysztof Atlasiewicz (with Claude).** The report covers the photo of the form (one neat hand, no corrections, times in the
header consistent; a phone photo cannot judge paper or ink) and 4,000,000 simulated messages of 97 letters on Enigma I, UKW B. Neighbours that differ by
one place in the alphabet, up or down: 21 in the text, 7.4 on average in the simulation, 21 or more in 7-26 messages per million. Checked here with our
own simulator (600,000 messages, three plaintexts): mean 7.4-7.5, 21 or more in 4 messages; by the binomial 1 in 92,000. The plaintext makes no
difference, not even "ABC...". For neighbours that differ by one or two places the report gives 36; the text has 34, or 33 without Y-A (36 only if the two
doubles EE and GG are counted). 34 or more is about 1 in 900,000, and this count was chosen after seeing the text. An indicator of three letters in a row such as RST: 1 in 732.
So the 97 letters are very unlikely to be the output of an Enigma I with UKW B, whatever the plaintext. Who made them and why (exercise, filler,
later forgery) is not known. The 28 wheel orders not run have low priority.

**28 Dec 2026, issue #182, Krzysztof Atlasiewicz (with Claude): second run, 6,000,000 messages, and the code.** The author confirms the count of 34 (doubles left out).
One place apart: 21 or more in 61 messages, highest 24. One or two places apart, doubles left out: 34 or more in 6 messages, highest 35. With doubles: 36 or more in 154
messages, highest 41. The program is `enigma_neighbours.c` (MIT licence, Copyright (c) 2026 Krzysztof Atlasiewicz). It was not compiled here. A line-by-line copy of its
Enigma in Python gives the known test vectors (BDZGO; EWTYX with all rings at B; the double step ADV, AEW, BFX, BFY) and a mean of 7.4 neighbours in 12,000
messages. The conclusion does not change.

## Remaining gaps

- The whole message (97 letters) - blocker: not-attempted; 28 of the 60 Enigma I / UKW B wheel orders of the main97 pass are not searched, nor the left-wheel step variants (kleft 0..3), the 92-letter variant or UKW C (Friederes's 2023 search of the other reflectors also found nothing)
- A clear copy - blocker: needs-physical-access; the recipient's copy (OKW) or the sender's file (BA-MA RH 19 XIV, OB Oberrhein) could hold the plaintext; neither is online
- Authenticity of the form - blocker: needs-physical-access; the alphabet-sequence excess of issue #182 (21 neighbours one place apart against 7.4 expected) speaks against Enigma output; the photo shows nothing wrong, and paper and ink can only be judged on the form itself

## Escalation

- [n/a] siblings: a single message; no other traffic of this net in this key is known
- [n/a] clear-pages: the form carries no clear text beyond its header
- [n/a] known-keys: no key list for January 1945 of this net is published
- [x] print: Schmeh 2019 and 2021, Tomokiyo's unsolved list and Friederes 2023 (thesis, bomm) checked; no reading
- [ ] key-rebuild: ciphertext-only search of 32 of 60 wheel orders done, no plaintext; the rest not run
- [ ] retry: not reached
