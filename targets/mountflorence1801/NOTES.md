# Mountflorence → Madison, Paris, 18 March 1801 (catalogue 480)

Status: read in part (16 Nov 2026, recounted over cipher words: 12 of 16 words, 75.0%; was read, counted over code groups). Since 1 Dec 2026 the folder also holds a second letter in the same code, Mountflorence to C. C. Pinckney, 13 Oct 1798 (found by Andrew Beling, issue #1038), counted on its own: 6 of 40 cipher words sure (0.15): decoded, not read. By the read bar of 1 Jan 2027 the 1801 letter counts as read (75.0%); the entry stays read in part because of the 1798 letter.

## Result: key recovered from the ciphertext alone; all 39 code groups decoded (26 Oct 2026, one session)

> I have it from very good Authority, DUPONT, that Spain has ceded to France, not Florida, but[?] the[?]
> Mississippi[?], with all its Dependencies. This was done by some of the secret Articles at[?] LUNEVILLE, as
> Compensation for TUSCANY, given by France to PARMA.

Reproduce: `python decode.py` (reading), `python decode.py check` (alphabetical order of the key), `python decode.py tsv`.
Key with grades: `key.tsv`. Group-by-group reading: `reading.txt`. Transcription: `ciphertext.txt`.

## The document

- James Cole Mountflorence (American consular agent and chancellor at Paris) to the Secretary of State, Paris,
  18 March 1801. Addressed to John Marshall, received under Madison (docketed by Jacob Wagner, received 12 June).
- NARA, RG 59, Despatches from US Consuls in Paris (microfilm T1), roll 1, **frame 0097** (catalog NAID 211302912,
  `https://catalog.archives.gov/medialz/dc-metro/rg-059/302031/T1/T1-01/T1-01-0097.jpg`). The 6 March 1801 letter
  is frame 0093. One page; two sentences in code, then clear text on the Council of Prizes and six US ships in
  quarantine at Malaga.
- Printed: Papers of James Madison, Secretary of State series, vol. 1, p. 27 (abstract: "Partly in code; key not
  found. Coded section apparently discusses Louisiana cession"); full transcription with the code numbers undecoded
  on Founders Online, Madison/02-91-02-0009 (added 2015).

## Transcription

39 code groups (measured, `ciphertext.txt`), 25 distinct, range 207-756. The groups were checked one by one against
frame 0097. **One correction to Founders:** the fourth group after "Compensation for" is **251**, not 250. Every
other group agrees.

Separators carry the structure: groups joined by full stops spell one word letter by letter (four runs: 6, 9, 7 and
5 groups); groups separated by commas are whole words.

## The system

A small one-part code: the numbers rise with the alphabet. Single letters stand at the head of their section
(A 207, C 251, D 357, E 377, I 460, L 475, M 500, N 529, O 544, P 640, R 660, S 664, T 684, U/V 723, Y 756), and
words follow their initial letter in order (at 228, but 249, by 250, Florida 432, France 434, Mississippi 521,
secret 666, Spain 679, the 688, to 719). All 25 values in use keep strict alphabetical order (`decode.py check`).
About 550 numbers between A and Y, so a code of some 600 groups. Not the Armstrong THE=972 code
(`targets/armstrong/`), where 'the' is 972.

## How the key was found

1. The 9-group run `475.723.529.377.723.460.475.475.377` has the pattern ABCDBEAAD. LUNEVILLE fits with U and V one
   letter, and the treaty of Lunéville (9 Feb 1801) is five weeks old and disposes of Tuscany.
2. The 5-group run ending the letter, `640.207.660.500.207`, is ABCDB: PARMA. The 7-group run after "Compensation
   for" shares 207 (A) and 529 (N) with these: TUSCANY. The 6-group name after "Authority" then reads
   D-U-P-O-N-T from letters already fixed (U, P, N, T) plus two new ones.
3. The letters come out in rising numerical order, which shows the code is one-part, and every word group is then
   bracketed by the letters around it: 679 between S 664 and T 684 = Spain ("679 has ceded"); 434 between E and I
   = France; 666 between S and Spain = secret ("some of the 666 Articles"); 432 just before France = Florida;
   521 between M and N = Mississippi; 688 and 719 between T and U = the, to; 228, 249, 250 between A and C = at,
   but, by.
4. The decipherment, made from the Founders text, needed 250 to be both C (TUSCANY) and "by" (given by France),
   so the reading predicted that one of them was a slip and that C ought to be 251. Frame 0097 shows 251 in TUSCANY
   and 250 for "by": the prediction held and the Founders transcription has a misprint.

Method: **key recovered from ciphertext-only** (pattern words, the order of the key, and probable words from the
known terms of the 1800-1801 treaties). No plaintext of the letter and no existing key were used.

## Grades and doubts

- Fixed by spelling (S, cross-checked between names): the 15 letter values, 27 of the 39 tokens.
- Inferred (I) from the alphabetical slot and the sense: 10 word groups, 12 tokens. Spain, France, secret and
  Florida are narrow (slot plus sense). Weaker: 521 Mississippi (any word from Mi- to My- fits the slot; "the
  Mississippi with all its Dependencies" is the sense), 249 but, 228 at, 688 the (common words, chosen from the
  slot and grammar). These are marked [?] in the reading.
- "Dupont": the informant is not identified. Pierre-Samuel du Pont de Nemours was in America in March 1801; another
  Dupont in Paris is meant, or the name is used loosely.

## Historical sense

Spain retroceded Louisiana to France by the secret treaty of San Ildefonso (1 Oct 1800), in exchange for a kingdom in
Italy for the Duke of Parma's son; the treaty of Lunéville (Art. 5) gave Tuscany to the Duke of Parma's house, and the
convention of Aranjuez (21 March 1801, three days after this letter) settled it. Spain refused to give up the Floridas.
Mountflorence's report matches all three points: Louisiana ("the Mississippi with all its Dependencies"), not Florida,
in compensation for Tuscany. His attribution to "secret articles at Lunéville" is his informant's version.

## Prior work

- Madison Papers editors (1986): key not found, sense guessed (Louisiana cession).
- David Humphreys to Madison, 10 April 1801 (abstract): could not decode a Mountflorence message with the key State
  had given him, so the code is not Humphreys's.
- Web search 26 Oct 2026 (correspondents, date, Founders, Tomokiyo's American list): no decipherment found. First
  decipherment, so far as known.

## Read share over cipher words only (16 Nov 2026)

README Conventions now count the read share over the words written in cipher, holes by words, sure words only. The
coded part of the letter is two sentences standing among clear words (the clear words of the same sentences, and then
the news on prizes and Malaga, which `reading.txt` does not hold). Separated by hand from `decryption.txt`, which lists
the coded words group by group: 16 cipher words (DUPONT, LUNEVILLE, TUSCANY and PARMA spelled letter by letter; Spain,
to France, Florida, but, the, Mississippi, secret, at, by France to: 12 words read from their alphabetical slots). The
four marked [?] in the reading (but, the, Mississippi, at) are holes: **1.0 -> 0.750 (12 of 16 words)**. The old 1.0
was 39 of 39 code groups given a value, a count of tokens. Class **read -> read in part**; the key stays recovered.
The measure cannot be declared: the reading file sets the coded words inside clear words without a mark, so
`v10_relabel.py` reports the whole file (0.918, not split).

## Remaining gaps

- 521 (Mississippi), 249 (but), 228 (at), 688 (the) - blocker: too-short; each occurs once in a 39-group message in a one-part code of some 600 numbers, only the alphabetical slot and the sense fix them. The second message in this code (13 Oct 1798, below) does not settle them: 521 and 688 do not occur in it, and 228 and 249 occur once each, next to a group that is not read (524) or only proposed (642, Paris)
- 1798 letter: 501 (twice) and 524 - blocker: too-short; one-part code, no value fixed by spelling or slot (the Pinckney edition's McHenry for 501 fits only if the code files Mc as Mac)
- 1798 letter: 66[?] in DANDRIGE, [?]64 in SEAMEN and 472 in MAKE - blocker: needs-physical-access; digits hidden in the binding gutter of the bound volume, filmed as a black bar; Pinckney's received copy (if it survives) or the volume opened at the gutter would settle them
- 1798 letter: the 25 word values proposed from position and sense (448 Hague, 522 Mr, 667 secretary, 668 Secretary of State, 642 Paris ...) - blocker: too-short; each fits its alphabetical slot and the sense, which is how they were chosen, so the order is no evidence for them

## Escalation

- [x] siblings: frames 0082-0099 of T1 roll 1 viewed on a contact sheet (with the 6 March 1801 Mountflorence letter,
  frame 0093); no other coded page seen there
- [x] clear-pages: none; the clear text of the letter is on other subjects
- [x] known-keys: the Armstrong THE=972 code (1806-10) is a different code ('the' is 972 there, 688 here); Humphreys's
  State key is ruled out by his 1801 letter
- [x] print: Madison Papers SS 1 and Founders: undecoded; nothing else found
- [x] key-rebuild: whole key rebuilt from the four spelled names and the alphabetical order
- [x] retry: the four weak word values were retried against the second message in this code (13 Oct 1798, Andrew Beling, issue #1038): 521 and 688 do not occur in it; 228 and 249 fit their new contexts but stand next to groups not read (524) or only proposed (642), so nothing is settled
- [ ] lead, not tried: the part of a cipher Pinckney sent Pickering on 22 June 1799 (Massachusetts Historical Society; calendared in the Pinckney Statesmen edition), after Pinckney's letter of 18 June 1799 (PNKY-01-03-02-0001-0062) said the cipher of an enclosed Mountflorence letter was one he had made for his letters with Murray at Paris; probably a key, perhaps of this code

## Second letter in this code: Mountflorence to C. C. Pinckney, 13 Oct 1798 (issue #1038; decision of 1 Dec 2026)

Andrew Beling (ajbeling), with AI agents, found a second letter in this code (issue #1038, 28 Nov 2026): Mountflorence to
C. C. Pinckney, [The Hague], 13 Oct 1798, NARA RG 59, Despatches from U.S. Ministers to the Netherlands vol. 3, microfilm
M42 reel 4, frames 0282 (right-hand page) and 0283 (naId 188770022). `targets/murray1801/scan/vol3_codes.md` had listed
these frames as "possibly different code". With `key.tsv` unchanged, MURRAY and ME spell with no new value; LOGAN needs
one new letter, G = 438; MAKE needs K = 472, a group at the edge of the binding; DANDRIGE (so spelled) and SEAMEN each
need a digit hidden in the binding. 62 code groups, 40 cipher words ("Secretary of State" counted as three). Two of his
AI readers transcribed the frames separately (60 of 62 groups agreeing; the other two are the binding digits); Brice
Dudout's agent re-transcribed them from full-resolution crops (29 Nov 2026: all 62 agree, same two holes).

Brice Dudout's frozen test (29 Nov 2026; key at d51449e7, transcription, word list and script hashed before the run):
L = 1.000 on 26 known letters in 6 spelled words, against a best of 0.538 for 200 shuffled keys (mean 0.089): pass, but
weak: the run was not blind (the decode had been read), the wildcard matching is loose (DAND?I?E is "covered" by
*dandyize*), and 26 letters are far below 300 characters. It supports the key's letter values on this letter; it does not
validate the key. M42 reel 4 frames 0276-0300 and T1 roll 1 frames 49-84 checked by him: no other page in this code.

**Decision by Daniel Bourdeau, 1 Dec 2026.** Applied by Claude (AI agent) for him:
- The letter is filed here as a **second document**, counted strictly with Brice Dudout's count: `transcription_1798.tsv`
  (one row per cipher word, from the issue; not compared with the frames here), `decode_1798.py` and its output
  `decryption_1798.txt`, `reading_1798.md`. **6 sure** (France, to, MURRAY, ME, M&c&c&c&c, M&c&c&c&cY), **31 probable**
  (LOGAN, MAKE, DANDRIGE, SEAMEN; at and but beside groups not read or only proposed; 25 word values from position and sense), **3
  unresolved** (501 twice, 524): **6 of 40, 0.15**, 92.5% by sense; decoded, not read. Counted by hand from the decryption.
- **438 = G (grade S, fixed by LOGAN, also in DANDRIGE) and 472 = K (grade U, uncertain: the group ends at the binding)**
  go into `key_addendum_1798.tsv`. `key.tsv` is left as it was (Brice Dudout's test froze it). The 25 proposed word
  values are not key values; they stay `[?word]` in the reading.
- The 1801 letter's class, counts and page text about it are unchanged (12 of 16, 0.75; `outcome.fraction_read` stays
  the 1801 figure). The four place-fixed groups of 1801 stay as they were (Remaining gaps).
- Prior reading of the 1798 letter: the Pinckney Statesmen Digital Edition (ed. C. B. Schulz, Rotunda, 2016,
  PNKY-01-02-02-0007-0175; subscription, not seen here) reads the spelled names (Murray, "make me his secretary",
  Dandrige, King's secretary, Logan, Seamen) and gives McHenry for 501, per Andrew Beling; it guessed Gerry for 434 and
  "with France" for 749-220, where the key gives France and "with America" is proposed. Recorded in `profile.json`.
- `targets/murray1801/scan/vol3_codes.md`: the entry for frames 0282-0283 now says that they are in this code.
- Credit: Andrew Beling (ajbeling), with AI agents: the find, the transcription, the decode and the reading of the 1798
  letter; Brice Dudout (with Claude): the re-transcription, the frozen test and the strict count.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the scripts ran and gave the figures below; the microfilm frame was not opened.)

Independent blind verification of the primary 18 March 1801 letter by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity) against a fresh full-resolution download of NARA RG 59 T1 roll 1 frame `0097` (`T1-01-0097.jpg`, `4112 x 3712` px) and a 1:1 crop of the coded paragraph, transcribed before opening `ciphertext.txt` or `key.tsv`:

- **1801 letter (`frame 0097`, `39 / 39` exact groups).** Every three-digit code group, dot separator (spelled runs `DUPONT`, `LUNEVILLE`, `TUSCANY`, `PARMA`), comma separator (whole-word groups), and clear English word on frame `0097` matches `ciphertext.txt` exactly — independently reading **`251`** (fourth group of `TUSCANY`, `684.723.664.251.207.529.756`) on the first blind pass and confirming the Founders Online `250` misprint, as well as the header (`Paris 18th March 1801`), address (`The Hon.ble Genl. J. Marshall, Secretary of State, Washington`), signature (`J. C. Mountflorence, Quay Malaquais Nº 1`), and Stephen Cathalan Jr.'s 18 July 1801 Marseille forwarding endorsement on the left leaf.
- **Script reproduction (`python -B`).** `decode.py` reproduces the full two-sentence reading cleanly; `decode.py check` confirms `alphabetical order holds for all 25 values`; `decode_1798.py` reproduces `decryption_1798.txt` cleanly (the 1798 M42 frames `0282`–`0283` were not re-fetched here; this image verification covers the 1801 letter on frame `0097`). Existing transcription, key, and reading files are left untouched.

