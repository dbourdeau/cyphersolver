# Chav in Le Figaro, 30 May and 2 June 1893

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The writer on 30 May asks for a quick return. The secure part of 30 May reads **“Santé. Revi[ens] vite. T'aime pl[us] q[ue] jam[ais].”** The letter values follow a simple rule. The locally frozen held-out test on 2 June **failed, 2/10**. The full rule was recognized after opening the 2 June image. Figure 2 remains unresolved.

| Source gallica.bnf.fr / Bibliothèque nationale de France | Print and proposed reading |
| --- | --- |
| [30 May, 6005](https://gallica.bnf.fr/ark:/12148/bpt6k282551h) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930530-Chav.jpg) | [Print](6005_transcription.txt) · [Literal](6005_decryption.txt) · [French](6005_reading.txt) · [English](6005_english.txt) |
| [2 June, 6006](https://gallica.bnf.fr/ark:/12148/bpt6k282554n) · [Müller crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930602-Chav.jpg) | [Print](6006_transcription.txt) · [Literal](6006_decryption.txt) · [French](6006_reading.txt) · [English](6006_english.txt) |

## Letter key

Key recovered based on adjacent plaintext. We transcribed the clear phrase in the 6 June notice before fitting 30 May. Only the May cipher groups went into the substitution search. Craig Vander Galien’s substitution search used French text including pre-1891 notices in the [aureleindicia corpus](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/audit/donnees/annonces.csv). The May groups gave competing French fits, including REDI DITE and REVI VITE. Choosing p = V also gives VEUX. Reading u = Q between PL and JAM completes a reversed run from P to V. The earlier table left 3 open and took the slender stem in the penultimate group as 1.

Drop J, K, W and Y. Reverse each half separately.

    cipher  A B C D E F G H I L M   N O P Q R S T U V X Z
    plain   M L I H G F E D C B A   Z X V U T S R Q P O N

All 13 letter assignments in the original May table satisfy this rule. Of 14,950 ways to omit four letters, only this omission gives all 13 under the two-reversal assumption. The later reading of l adds B and h gives D. The remaining unobserved pairs are predictions. The choice of family was retrospective. The general device appears in [Didier Müller’s register](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) and [Eppie’s Étoile study](https://github.com/Eppie/figaro-ciphers/tree/93035394b2514fa3e2fde9ac84623779f5577761/workbench/etoile_1889), with a different alphabet.

## What the figures do

The proposed values 1 = M, 3 = C and 4 = X agree with replacing A, I and O by their vowel numbers. Applying that idea to 2 predicts G for E. This fails in JAM, PEN and BIEN, but it would give ELOIG, the start of *éloignés*. No single value of 2 fits all its places (Brice Dudout, issue #3510). The [replay table](key.tsv) retains May’s 2 = J on both dates. The three proposed June N values are editorial changes.

    30 May    SANTE REVI VITE TAIME PL Q JAM TOU PEN VEUX BAIS CARE
    2 June    COM SOM ELOIJ PEJ S CES A BIEJ DOU BAI
    proposed  COM SOM ELOI[N] PE[N] S CES A BIE[N] DOU BAI

In May the final BAIS CARE probably means *bais[ers] care[sses]*. How TOU PEN connects to VEUX is unclear. A probable expansion of June is *Com[me] som[mes] éloi[g]n[és]. Pen[se] s[ans] ces[se] à bien dou[x] bai[sers].* This supplies the g of éloignés as well as changing the three endings. The [6 June clipping](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930606-Chav.jpg) has *pen. s. ces. à bi.* in clear before lmc bxz (BAI LON). The phrase echoes the proposed reading of 2 June.

## What failed

The next image was set aside locally. The catalogue already exposed fragments. On 2 June the [original table](frozen.tsv) gave **?OM SOM ELOIJ PEJ S ?ES A ?IEJ ?OU ?AI**, covering 24 of 29 positions. Only S and A matched whole words in the French lexicon. **5,332 of 10,000** shuffled tables tied or beat 2/10. The table lacked h, l and 3. No public timestamp establishes the order. [trial.py](trial.py) repeats that failed test and then enumerates the later letter rule. Neither the new assignments nor the altered readings of 2 enter the original score.

Double brackets mark the cipher. Square brackets mark all expansions and uncertainties. On the strict whole-word measure, even a clear abbreviation with supplied letters counts as a hole. This leaves 4 of 12 May groups and 1 of 10 June groups without supplies. The June notice is classified as decoded, not read. Its expanded French and English give a conjecture for comparison. The clear headings, the initial numbering and Ki are outside the count.

## Transcription doubts

- Raised m and the thin stem before ^mcs (30 May) - read: m and l; checked: image, decode, transcription; the raised letter repeats in T'AIME and JAM. The stem lacks the flag seen in c1g and 2^m1. The first copy, Navarro Leiva and Eppie have 1, giving MAIS. The change to l, giving BAIS, came after the June trial.
- Crosses and stems (2 June) - read: × as x, 1 at the ends of 3×1 and s×1, l in lcg2 and lmc; checked: image, decode, transcription; the two forms have different feet. Eppie distinguishes them too.
- Figure 2 - read: printed 2 at all four cipher positions; checked: image, decode, transcription; a change of value or a printing error remains possible. The separate leading 2 before Chav parallels 3 on 6 June.
- Figure 3 - read: 3 in May and twice in June; checked: image, decode, transcription; C gives CARE, COM and CES, but was not fixed before the trial.

## Remaining gaps

- May REVI, PL, Q, JAM and the closing TOU PEN VEUX BAIS CARE - blocker: too-short. The abbreviations omit their endings. The last clause admits more than one expansion.
- Figure 2 in JAM, ELOIJ, PEJ and BIEJ - blocker: no-key-material. No contemporary table settles J versus N or the proposed error.
- June COM SOM, the word with ELOI, PE, S, CES, BIE, DOU and BAI - blocker: too-short. The clear echo on 6 June is itself abbreviated. It supplies no complete parallel.

## Escalation

- [x] siblings: Compared all three indexed Chav notices including the 6 June echo.
- [x] clear-pages: Compared the clear text of the clippings. Gallica refused the earlier full-issue request. On 24 December 2026 the full page of 2 June was opened (issue #3510 and its review): the notice is one line between two rules, with nothing missing before or after it. The edges of the notice of 30 May were not checked.
- [x] known-keys: Compared Müller’s system register and the Étoile alphabet. Neither gives the Chav table.
- [x] print: Checked the dated notices, solution lists and literature in PRIOR_ART.md.
- [x] key-rebuild: Enumerated all four-letter omissions and checked the proposed vowel numbering.
- [x] retry: Compared stems at enlargement and reread all four printed 2s. The 2 remains unresolved.

## Credit and AI disclosure

Didier Müller supplied the clipping index. Daniel Navarro Leiva and Eppie published comparison transcriptions. Craig Vander Galien directed the work. OpenAI GPT-6.3 Astra copied the notices, compared French fits, ran the failed test and identified the half-alphabet rule afterwards. Claude Opus 5.5 compared the print and checked the letter values and conflicting figure. GPT-6.3 Astra rechecked the clippings and prepared the replay. All image checks were by models.
