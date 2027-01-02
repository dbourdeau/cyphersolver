# King Manuel II to Queen Amélie, three code telegrams from Bussaco, August 1910 (ANTT PT/TT/CAM/M13, catalogue 408)

Status: attempted, open. The three telegrams are transcribed and dated; they are not read (WAINUT, 27 Oct 2026). joaocpst-code
found telegrams of 1910 in the same code with the words written above the groups and made a table of 359 values (issue
#3316, 23 Dec 2026). 29 of the 83 five-figure groups (34.9%) have a value.
Key state: partial.

Catalogue 408. Contributed by WAINUT (https://github.com/WAINUTAI). The work was done with AI language-model agents;
the transcriptions were made with a vision-capable language model from the DigitArq images. One telegram (m0021) was
also read by a second agent for its first sheet only; the rest has had one reading. On 23 Dec 2026 the groups of
m0021-22 that issue #3316 gives differently were looked at again on the images, and some were corrected.

## 1. The unit

- **Source.** Arquivo Nacional Torre do Tombo, *Documentos de D. Carlos, D. Amélia e D. Manuel II*, maço 13,
  PT/TT/CAM/M13, [DigitArq record](https://digitarq.arquivos.pt/documentDetails/fc51cb8d1cf34151a475a3a78f13c2a4),
  22 images, downloadable through DigitArq's JSON backend.
- **What is coded.** Only the three telegrams. The letters and cards (m0001-m0014) are in clear. m0001-m0002 hold a
  pencil text in telegram style signed Manuel ("Confidencialíssimo. Realisou-se hoje jantar no Paço offerecido Rainha
  Viuva ...", with question marks and "Paris terça-feira onze horas manhã"), which may be the decode of a London
  telegram of May 1910; its coded form is not in M13, and it does not match these three. That telegram, like the one
  behind Sabugosa's decode of 22 May 1910 (`targets/sabugosa1910`, related_clear.md), may be in another CAM unit; if
  either turns up, its decode is a crib for the code.

## 2. The telegrams

| images | route and date | items | clear words |
|---|---|---|---|
| m0019 | Bussaco -> Pena (Sintra), 2 Aug 1910, no. 62 | 3 groups | "Resposta A 22/2" [reading uncertain] |
| m0021 + m0022 | Bussaco -> Pena, 2 Aug 1910, no. 55, "urgente" | 54 (49 groups, five "06") | "Querida mãe Tudo bem Tempo lindo veio Sabugosa hoje" ... "Beijo mão Manoel" |
| m0015 + m0017 | Bussaco -> Pena (Cintra), 8 Aug 1910 | 36 (31 groups, "05", four "06") | "Querida Mãe. Recebi sua carta Tudo bem tempo lindo" ... "Beijo mão Manuel" |

The clear words, in English: "Dear Mother, all well, lovely weather, Sabugosa came today ... I kiss your hand,
Manuel" and "Dear Mother, I received your letter, all well, lovely weather ... I kiss your hand, Manuel". The stamps
are those of the Real Paço da Pena telegraph office (2 AGO 10, 8 AGO 10). On both long telegrams the word count on
the form (72 and 54) equals code items + clear words + address words, which checks the number of items.

Transcriptions: `m0015_transcription.txt`, `m0019_transcription.txt`, `m0021_transcription.txt`. Doubtful digits are
marked with a trailing ?. At Pena the receiver struck each group of m0021-22 through its third digit and dashed the
groups of m0015; what the marks mean is not known.

**Corrections to the first pass.** The first pass listed 15 groups of m0021, starting at 37708. The sheet has two
more groups before it (49105, first read as the four digits 4965, and 89864?), the group read 37644 is 39644 (as in m0015 and
m0022), and the telegram goes on for 37 items on m0022 (marked sheet 2). The receiver corrected 47183 to 97183 by
writing 9 above the 4; 97183 is also in m0015.

## 3. What the groups show (`python groups.py`, output in `groups_output.txt`)

- m0021-22 and m0015 share 37708, 39644, 93608 and 97183, and open with a parallel run after the same clear words
  "Tudo bem tempo lindo": `37708 ... 97183 39644 06/05`. Random telegrams of 36 and 54 groups over 00000-99999 share
  two groups in about 1 of 10,000 trials, so this is one code and probably one stock phrase.
- m0019 consists of the three groups of m0022 that are underlined in brown (57710 29134 70790). It is probably a
  service repetition of doubtful groups [our inference].
- Short items 05 and 06 stand between groups, as "03" does in King Carlos's 1903 telegrams.
- Sabugosa's alphabetical code (`targets/sabugosa1910`) does not fit: none of the 83 five-figure groups matches one of its 87
  known groups, as written or with the struck third digit dropped, and 67 of the 83 are above 23400, its highest known group.
  (Counted again on 23 Dec 2026. The first count named "veio 9019" as the last value; veio is 8975, and 9019 is Vista.)

## 3a. Values from other telegrams (`code_values.tsv`, `python apply_values.py`)

- **Source.** Telegrams between the King and Soveral, London and Biarritz, March to May 1910, in PT/TT/CAM/M05, M07 and M08, have the
  words written above the groups. The table of joaocpst-code gives 359 values with the image of each.
- **Result.** 29 of 83 five-figure groups (22 different ones) have a value, and 06 is the full stop. The values are in
  `m0015_decryption.txt` and `m0021_decryption.txt`; m0019 has none. This is not a reading.
- **Check on the images.** The maintainers' AI agent opened fourteen images of M05 and M07 on 23 Dec 2026 and saw 17 of the 22
  values there. Not seen: 39134 (o seu) and 71754 (Luiz) from M08, 61538 (se) from M07, 99004 (mais) and 71768
  (definitivamente) from M05.
- **Order of the code.** The last three figures behave like a page and the first two like a line. Of 114 neighbouring pairs on
  one page, 109 begin with the same letter; 300 shuffles of the words gave 16 at most. This supports the table as a whole.
- **Corrected on 24 Dec 2026.** Three points of the review, confirmed by the contributor on the images: 60548 has "subdividir" above it (was
  dar), 04025 "talvez conheça" (was dar a conhecer), and the first group of M07 m0001 is 35508, confidencial (was 36508). 36508 stays
  "confid. reservado urgente", from M07 m0007. The count of 29 groups does not change. "Subdividir" and "talvez conheça" break the
  alphabetical order of their pages (548 and 025); the contributor suggests that the clerk took 548 for 584 and 025 for 024.

## 4. Prior work

- No decode in M13 and no printed decipherment found (one web search by the first pass). The days fit the King's
  stay at Bussaco in August 1910 [not checked against the literature].

## Corrections to catalogue entry 408

- Date "1908-1910": the three code telegrams are of 2 and 8 Aug 1910.
- Place "unknown": Bussaco -> Pena (Sintra).
- "3 telegrams": confirmed (m0015+m0017, m0019, m0021+m0022).

## Remaining gaps

- The text of the three telegrams - blocker: workable. 54 of 83 five-figure groups have no value. No codebook found. More telegrams of
  1910 with the words written above the groups would give more values (section 3a).

## Escalation

- [x] siblings: the three telegrams compared; shared groups and the parallel opening listed
- [x] clear-pages: the clear openings and closings transcribed; M13's letters hold no decode of these telegrams
- [x] known-keys: Sabugosa's 1903-1910 code tested and ruled out; King Carlos's 1903 code has no values to test
- [x] print: one web search; nothing found
- [x] key-rebuild: 359 values from glossed telegrams of M05, M07 and M08 (issue #3316); 29 of 83 groups
- [ ] retry: use the page order of the code to limit the missing words, and look for more glossed telegrams. Other CAM units (Manuel II's papers) may hold
  decodes of his telegrams to his mother

## Files

- `m0015_transcription.txt`, `m0019_transcription.txt`, `m0021_transcription.txt`
- `groups.py`, `groups_output.txt`: counts, repeats, shared groups, chance control (standard library)
- `code_values.tsv`: 359 values with their source; `apply_values.py` writes `m0015_decryption.txt`, `m0019_decryption.txt`,
  `m0021_decryption.txt`

## Provenance and licence
`code_values.tsv` comes from joaocpst-code, issue #3316, CC BY 4.0, made with Antigravity (Gemini Neon).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Bussaco to Pena, Sintra, 2 August 1910](https://www.ww1ciphers.com/m/4218) (his count: 26 of 54 (partially deciphered)). João Costa and George Lasry read about half of the groups; under the 60% needed for "read in part". The lccompany entry is no longer a "solution".
- [Bussaco to Pena, Sintra, 8 August 1910](https://www.ww1ciphers.com/m/4216) (his count: 15 of 36 (partially deciphered)). João Costa and George Lasry read about half of the groups; under the 60% needed for "read in part". The lccompany entry is no longer a "solution".

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Bussaco to Pena, Sintra, 8 August 1910](https://www.ww1ciphers.com/m/4216). 42% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [Bussaco to Pena, Sintra, 2 August 1910](https://www.ww1ciphers.com/m/4218). 53% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
