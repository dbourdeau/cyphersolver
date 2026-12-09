# Charles IX's ciphered memorandum for Fourquevaux, to be shown to Philip II, January 1568 (Château de Pau, P.67.52.7.1-2)

Status: read in part (Brice Dudout, 2 Dec 2026; key validated by one pre-registered held-out test, 0.874 against a best control of 0.309; 277 of the 417 words of the pre-registered test portion exact = 66.4 % sure (68.1 % with the u/v labels of the blind plate; 94.5 % if the 117 half-right words are also counted as read by sense, which the 19 Nov rule does not allow); the plaintext was already known, so the key is the contribution).

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Images: **Musée national et domaine du château de Pau; photographs B. Lécussan.** The photographs were sent for private
study. **No image or derivative of them is in this repository**; publishing them needs the written consent of the
château's director.

## The document
Musée national et domaine du château de Pau, **P.67.52.7.1-2** (CCFr ark:/16871/004b1565678; gift of the Société des
amis du château, 1967). Three ciphered folios: the "mémoire" that Charles IX sent to his ambassador in Spain, Raymond de
Beccarie de Pavie, sieur de Fourquevaux, with the letter of 22 January 1568, to be explained to Philip II. A
transcription in clear by Fourquevaux's hand is kept with it, and the last page is signed "Charles" with a countersign.

Content: Charles IX explains, for Philip II's benefit (Fourquevaux is to present it to him), that the peace talks he held with the Huguenots after the Surprise de Meaux
(Montceaux, September 1567) and the siege of Paris were a feint. They gained time to arm the Catholics and to keep the
Protestant princes of Germany from helping the rebels. He sends Fourquevaux all the papers of the talks, up to the
dismissal of the Cardinal de Châtillon, and says he means to punish the rebels with the help of the Christian princes.

## Prior work: the plaintext is EXISTING
- The clear is attached to the piece (Fourquevaux's transcription), and it is printed: C. Douais, *Lettres de Charles IX
  à M. de Fourquevaux, ambassadeur en Espagne, 1565-1572*, Paris, Leroux, 1897, **no. LXXIII, pp. 139-143**, from the
  minute BnF fr. 16103 (ff. 260v and 351) and the copy fr. 10751. Covering letter: no. LXXII, Paris, 22 Jan 1568.
- Douais's *Dépêches de Fourquevaux* (vol. 3, App. I, no. 44) say Fourquevaux showed "le deschiffre du mémoire du Roy"
  to the Queen of Spain on 6 Feb 1568: a period decipherment is attested.
- Bulletin de la Société des amis du château de Pau, no. 30 (1966), p. 22, covers only P.65.27.1 (see `chauni1567`);
  this piece entered the collection in 1967.
- No publication of the **key** of this Charles IX-Fourquevaux cipher was found (search not exhaustive). This
  repository (catalogue.json, research/leads.json, targets/, open pull requests, main of 2 Dec 2026): the only
  "Fourquevaux" rows are a different lead (Ippolito d'Este to Fourquevaux at Parma, 1552). Nothing on Pau, P.67.52 or
  Charles IX 1568.

So we claim **no new text** and no solution. The contribution is the key, rebuilt and validated once on held-out text.

## The key (`dudout/KEY-v2.json`, 50 entries)
Homophonic symbol substitution with a small nomenclator. Labels are those of the blind transcription
(`dudout/transcription/SIGNES-V2.md`); the first value is the one used for decoding, the others are homophones or
confusions seen in training.
- e = aʒ, ω, ʒ; a = ϖ (barred ꝏ), u; o = closed ꝏ, ꝏ with a rising stroke, a; i = o, ſ, bent cross (also y);
  u/v = ʒ with a stem, arched n; n = 4, dotted 4, †; t = ꞓ with a tail; s = ∴; r = ı; l = ×; x = ϰ; p = ℓ/£;
  d = a with a rising stroke; c = 8; m = ꞓn; f = ƀ; ff = ʒ with a hook; b = lying loop; g = I; q = 4 with a hook;
  z = ♯; ll = φ; ss = large X; nn, rr, omm = their own signs.
- Nomenclator (11 codes): que, qui, le(s), ce, faict, pour, par, leur, Sa Majesté (also le Roy), comme, armes.
- A dot "." is a null.

## Protocol (everything in `dudout/`, see `dudout/README.md`)
1. **v1 (failed, declared).** Blind transcription of p. 1 by an agent that had no key and no clear; key built on lines
   1-14; pre-registration and manifest stamped RFC 3161 by freetsa.org at 2026-12-02 11:56:44 GMT; one measure on lines
   15-30: character agreement **0.800**, best of 200 controls 0.281. **FAIL** (bar 0.85). Lines 15-30 are spent. The
   main cause: the transcription had merged the barred ꝏ (a) with the closed ꝏ (o).
2. **v2 pre-registration** (`PREREG-fourquevaux-v2.md`, SHA-256 `5dc9aad7…acfb8`, freetsa 16:41:11 GMT), written before
   anyone read the test portion: a new, finer blind transcription of pp. 1-2; key on p. 1 lines 1-30 only; test on
   **p. 1 lines 31-39 and all of p. 2**, never transcribed or decoded before; same metric and bar.
3. Blind transcription v2 by an agent with no key, no clear and none of our notes (`transcription/RELEVE-V2.txt`,
   3,321 signs, 60 labels), frozen at 17:26:59 GMT. Key v2 built on P1-L01..L30 only, aligned by script on Douais's
   text (`TRAIN-V2.txt`, `tools/align_v2.py`), frozen at 17:29:36 GMT. Reference = the rest of Douais's text
   (`REF-V2.txt`, OCR corrected by hand before the measure). Deviations E1-E5 declared before the measure in
   `ADDENDUM-PREREG-v2.md`. Manifest (`MANIFEST-v2.sha256`) stamped at 17:30:17 GMT.
4. **One measure** (`tools/mesure_v2.py`, after `shasum -c MANIFEST-v2.sha256`):

| | value |
|---|---|
| test portion | p. 1 L31-L39 + p. 2 L01-L36 (new) |
| test signs / decoded letters / aligned reference letters | 1,852 / 1,948 / 1,977 |
| character agreement | **0.874** |
| 200 permuted keys (seed 2568) | max 0.309, mean 0.274 |
| rule | ≥ 0.85 and ≥ max + 0.30 (= 0.609) |
| verdict | **PASS**: key validated (margins 0.024 and 0.566) |

p. 3 is untouched, kept as a reserve.

## Reading by sense (Daniel's 95 % rule) and why the status is "read in part"
`dudout/MOTS-POSTHOC-v2.txt` (post hoc, not decisive) compares the raw decode with the aligned words of Douais's text:
a word counts as read by sense when at least half its letters are right, and as missed otherwise. Nothing is retouched.

| portion | words | missed | read by sense |
|---|---|---|---|
| **whole pre-registered test portion** | 417 | 23 | **66.4 % sure** (277 exact); 94.5 % by sense (394/417, 117 half-right words included) |
| first part, to "…en paix et tranquilité" (920 letters) | 200 | 4 | 98 % |
| rest of p. 2 | 217 | 19 | 91 % |

Count corrected on 3 Dec 2026 (our own hostile re-reading): the first count gave 419 words, 25 missed, 94.0 %; it counted two isolated semicolons of the reference as missed words (two empty `‹›` tokens in `dudout/MOTS-POSTHOC-v2.txt`). Status unchanged: 95 % would need 397/417.

The only portion fixed before the result is the whole test portion. **Counting sure words only (rule of 19 Nov, round 12 review): 277/417 = 66.4 %**; the 117 words with half or more of their letters right are probable at best, so the 94.5 % by sense is a generous figure and is kept only as the contributor's measure. The 98 % on
the first 920 letters comes from a split made after the measure, so we do **not** use it to claim "read".

From about P2-L18 the blind transcription notes the u/v sign (ʒ with a stem) as `Zh` instead of `Z` (P2-L01..L17:
Z 41 / Zh 2; P2-L18..L36: Z 3 / Zh 40); the key reads `Zh` as *ff* ("pfblier" for "publier"). A blind sign plate (`dudout/planche-zh-0212/`, 3/3 hidden controls, answered by Brice Dudout on 2 Dec 2026) confirmed the u/v `Zh` drift at 16 of 17 tested places (one undecided).
Correcting those labels gives **284 exact words instead of 277 (284/417 = 68.1 % sure) and still 23 misses (94.5 % by sense)**: the drift lowers the
quality of the decode, not the count of misses. The remaining misses come from nomenclator codes unseen in training
(que, Sa Majesté, ce, aux…) and from one `Ib` (= f) where the sense needs *i* ("qfofilz" for "quoi ilz"), not from the
drift. Our first explanation of the misses (the drift) was wrong. Status stays **read in part**. The measure itself is
not changed: the plate is a reading aid on a spent portion, not a new test (`dudout/planche-zh-0212/ADDENDUM-PLANCHE-ZH-0212.md`).

## Transcription doubts
One line per doubtful sign or stretch (the checker reads each bullet as one line). The photographs are the contributor's, not in the repository; "image" below means the blind transcriber's own look at them while transcribing (RELEVE-V2-NOTES.md, "Zones douteuses"), unless a plate is named. Where the doubt was never looked at again, the line says so.
- `Zh` / `Z` (p. 2, from L18) - read: decoded as frozen (`Zh` = ff), the plate reads Z; checked: image (blind sign plate planche-zh-0212, 3/3 hidden controls, Z at 16 of 17 tested places, 1 undecided), decode (against Douais, label counts); the frozen transcription is not changed, the correction lives in the plate addendum.
- `OO` vs `OOb` vs `OOa` (all pages) - read: OOb = a, OOa = o, OO = o; checked: decode (training alignment, v2 key), image (not re-looked at since the blind transcription); v1 had merged them, and the v1 addendum's guess (rising stroke = a) is refuted by the v2 training.
- `4d?` (P1-L13, L19) - read: 4 (n), the dot may be a stain; checked: image (flagged once by the blind transcriber, not re-looked at), decode (not tested sign by sign).
- `aj?` P1-L07, L31; `Cq?` P1-L08; `o?` P1-L17; `n?` P1-L25; `m?` P1-L37 - read: as labelled (pale or damaged strokes); checked: image (flagged once by the blind transcriber, not re-looked at), decode (not tested sign by sign).
- `x?` P2-L06, `L?` P2-L24, `4t?` P2-L29, `sl?` P2-L31, `OOd?` P2-L33 - read: as labelled (`4t`, `sl` are outside the key and decode "#"); checked: image (flagged once by the blind transcriber with coordinates, not re-looked at), decode (the `4t` and `sl` signs come out "#", the others not tested sign by sign); positions in `dudout/transcription/RELEVE-V2-NOTES.md`.
- `Zh? Oc?` P2-L17 - read: as labelled; checked: image (flagged once by the blind transcriber, not re-looked at), decode (falls in the p. 2 stretch before the `Zh`/`Z` drift, not tested sign by sign).

## Remaining gaps
- p. 2 from L18: 19 words missed by the raw decode (nomenclator codes unseen in training, and one `Ib`/i; the `Zh`/`Z` drift was checked by a blind plate and corrected in the labels only) - blocker: open-codes; workable by us, see Open items.
- Nomenclator codes seen only in the test portion (U, =, M, Cqb, BZ, Zo, Lu, 4t, sl, l) decode as "#" - blocker: open-codes; their values are given by Douais's text but were not added to the frozen key; workable by us, see Open items.

## Open items
Not gaps with an outside blocker: nothing outside this project stops them.
- p. 3 is not transcribed, kept as a held-out reserve for one fresh test of a key v3. Asked of the contributor on 3 Dec (maintainer comment): a key v3 with the open codes added from Douais's text, tested once on p. 3; no answer by 5 Dec. The photographs are with the contributor.
- Retry of the 19 missed words and the "#" codes with that extended key, and a regrade: not done at the 5 Dec 2026 round-12 review.

## Escalation
- [x] siblings: P.65.27.1 (Chateau de Pau, 1567, `chauni1567`) is in the same cipher family; read with this key.
- [x] clear-pages: the period transcription kept with the piece was not used (the printed text was the reference).
- [x] known-keys: no published key of this cipher found.
- [x] print: Douais 1897, no. LXXIII (the plaintext).
- [x] key-rebuild: v1 failed, v2 validated once on fresh text.
- [n/a] retry: not done, and not blocked from outside: it needs a key v3 and the untouched p. 3 as test, both with the contributor (see Open items); marked n/a here only because no fresh portion is held in this repository to retry on.

## Credits
Musée national et domaine du château de Pau; photographs B. Lécussan (the museum also sent its 1966 bulletin).
Plaintext: C. Douais (1897), from the BnF minute. Brice Dudout chose the target and set the rules (blind transcription,
key frozen and stamped before a single measure, Daniel Bourdeau's 95 % rule, images kept private); the transcription,
key, measure and write-up were done by Claude Opus 5.5 agents.
