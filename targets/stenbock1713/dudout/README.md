Status: decoded, not read (Brice Dudout; v2 of 3 Dec 2026). Stenbock's petition to Charles XII: **720 of 1,192 cipher groups
sure (60.4%)**; sure + probable 1,087 of 1,192 (91.2%), 943 of 1,014 outside the held-out p. 705 (93.0%); Daniel Bourdeau's 95%
rule not met. Most of the probable part rests on an independent reading by Fable (Anthropic API), not checked by a person.
Lit. L letters: period decipherment by Erlund, verified, not claimed.

# stenbock1713: Erlund's Lit. L checked, and Stenbock's petition to Charles XII decoded, not read (Brice Dudout)

Write-up (published 15 Nov 2026 as it stood, limits stated; it shows the C04 figures): https://bdudout.github.io/europe-chiffree/en/copenhague-1714.html

## Source

C. C. Erlund, *Geheime Nachrichten von dem Schwedischen Grafen M. Stenbock* (Sonderburg 1732), Riksarkivet,
Manuskriptsamlingen SE/RA/760004/42, IIIF R0000422 (388 images, public domain mark). No image is included here.

## 1. Lit. L letters (Stenbock to Malmberg, 1714): existing decipherment, verified

Erlund broke the captivity cipher in 1714 and wrote his German decipherment between the lines (Lit. L, pp. 377 ff.,
images 144-149). We transcribed his key (Lit. F, p. 160, image 86: `key_litF.json`) and checked it on two lines of the
letter of 21 July 1714: 62/63 clear signs agree (0.984). See `litL_check.md`; the protocol, the two lines, the script and its
output are in `evidence/litL/`. Not a first decipherment: "read from existing decipherment", with our key check as verification.

## 2. Stenbock's petition to Charles XII, [1 May] 1714: decoded, not read

A long draft "Stormäktigste Konung", seized among Stenbock's papers and copied by Erlund (pp. 697-707, images 305-309), is
in a different code, which Erlund glossed only in part (whole lines of dots). Key recovered from the adjacent plaintext
(Erlund's glosses), partial:

- **one-part chancery dictionary**: words about 319-1087 in alphabetical order (danske 473, folk 547, Konung 653, och 764,
  til 997, Wismar 1064); a consonant x vowel syllable grid in 99-182 and ordered syllable bands up to c. 315 (proposed by
  Fable, see v2); letters with homophones below; repeated-letter codes for countries (eee Holstein, AAA Schleswig, CCC Stettin,
  ggg Sweden, nn Finland, ff France).
- **count, group by group, sure first** (`petition_groups.tsv` -> `petition_counts.py` -> `petition_counts.txt`):

  | portion | sure | sure + probable | C04 (27 Oct): sure / sure + probable |
  |---|---|---|---|
  | whole petition, 1,192 groups | **720 (60.4%)** | 1,087 (91.2%) | 714 (59.9%) / 974 (81.7%) |
  | outside p. 705, 1,014 groups | **653 (64.4%)** | 943 (93.0%) | 655 (64.6%) / 844 (83.2%) |
  | p. 705 (held out), 178 groups | **67 (37.6%)** | 144 (80.9%) | 59 (33.1%) / 130 (73.0%) |

  By the sure-only rule the petition is **decoded, not read**. Our count of sentences was not redone; your figures for C04
  (72.8% of words sure, 9 of 36 sentences clean) are not met by v2 either.
- **validation on the held-out page p. 705** (`evidence/c03/`): 14 of the 16 words Erlund wrote there fall at or inside the
  interval predicted from the other pages (0.875; permuted control mean 0.11; threshold 0.80 written before). A second
  proposal of values (Fable's, 11 Nov 2026) was measured once on the same page against 200 shuffled tables with a
  pre-registered protocol (`evidence/fable_lot5/`): W 0.213 against best control 0.067; Erlund's glosses 8/10.
- **crib** (`evidence/c04/`): O. Malmström, *Magnus Stenbock i fångenskapen* (1901) quotes four passages of the same letter,
  dated 1 May 1714, from the Danish copy: 115 of 139 groups right, 10 wrong, 14 unresolved under the frozen C03 table (92%).
- The protocols were frozen on our machine only, before the holdout convention of PR #1014: see `evidence/README.md`.

### v2 (3 Dec 2026): independent reading by Fable, integrated as probable

`petition_reading_v2.md` lists what was taken from an **independent reading by Fable (Anthropic API), not checked by a person**
(the 99-182 grid, the ordered bands, 14 number re-readings, 93 = t), what was set aside and why (699.8 "twungne",
703.15 "slutet", 707.3 "innerligen": each against Erlund's gloss or a sure value), and the text line by line. Nothing was
promoted to sure on Fable's word; two sure groups (588 "hafwer") went down to probable.

Files: `petition_transcription.txt` (two passes, Brice Dudout's blind rereading integrated), `petition_groups.tsv` (v2),
`petition_counts.py` / `.txt`, `petition_reading_v2.md` (v2 text), `petition_reading_sv.md` and `petition_translation.md`
(established Swedish text and English translation, C04 state), `evidence/` (see its README).

## Prior art and limits

- Malmström 1901 quotes about 12% of the petition from the Danish Rigsarkivet copy ("Handlingar rörande Fredrik IV:s
  historia"); a complete period Danish decipherment very probably exists in Copenhagen. **Not seen.**
- A Danish print of 1716 against Stenbock is reported (Kraack catalogue), not located; A. Marklund, *Stenbock. Ära och
  ensamhet i Karl XII:s tid* (2008), not consulted.
- Fable's number re-readings (0/6, 4/9, 2/4, 3/8 confusions) are not checked on the image.

Credits: Daniel Bourdeau (catalogue 455; location of the letters and of key E 4698; Erlund as the period decipherer);
C. C. Erlund (period decipherment); O. Malmström (1901 quotations); S. C. Pedersen, "Postspionen" (enigma.dk); Fable
(Anthropic API), independent reading of 11 Nov 2026 (grid, bands, re-readings), not checked by a person.
