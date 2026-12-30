# Personal notice headed NOV I.—Queenie in The Standard (London), 3 September 1892 (`standard1892nov1`)

Status: read (29 Dec 2026). One five-line personal notice, 38 cipher words, 185 cipher letters (41 phase-tagged symbol types across two word-switched alphabets), interleaved with clear-text English (`NOV I.—Queenie`, `&`, `I`, `B.`). From the native scan alone, 37 of 38 cipher words (97.4%) and 183 of 185 cipher units (98.9%) match the recovered dual-alphabet key verbatim, with a single print slip (`rivox` -> `cvild` for *c[o]ld*, handwritten `w` misread as `iv`). Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Saturday 3 September 1892 | p. 1, col. 2 (`PERSONAL, &c.`, headed `NOV I.—Queenie`) | Roman, 5 lines | 38 | 37 (97.4%) | 1 | no |

## How the cipher works

The notice uses a **dual-alphabet word-switched substitution** (`key.tsv`, 41 attested phase-tagged cipher symbols; per-word alphabet assignments in `phases.tsv`):

- **Alphabet 1 (`1/`, 21 words, 100 letters, 21 distinct symbols):** Standard Atbash (`a <-> z`, `b <-> y`, ..., `m <-> n`).
- **Alphabet 2 (`2/`, 17 words, 85 letters, 20 distinct symbols):** An arbitrary monoalphabetic bijection (`a->s, b->g, c->r, d->n, e->m, f->a, h->q, i->v, k->p, m->f, n->h, o->l, q->t, r->c, t->e, u->y, v->i, w->o, x->d, y->u`) with no shift or keyword regularity.

The writer switches between the two alphabets by phrase rather than by strict word parity, while keeping word division, capitalization (`Hfmyfib` = *Sunbury*), and clear-text connectors (`NOV I.—Queenie`, `&`, `I`, `B.`). Five two-word Atbash phrases omit an internal word space (`tlgslnv` = *got home*, `nbsvzig` = *my heart*, `blfiv` = *you're*, `xznvlfg` = *came out*, `wlmg` = *don't*); every letter inside all five decodes verbatim.

A worked passage (letter by letter across both alphabets):

    1/b 1/l 1/f 1/i   2/c 2/t 2/r 2/t 2/k 2/q 2/v 2/w 2/d   {&}   2/n 2/t 2/f 2/c 2/q 2/o 2/t 2/a 2/a   2/o 2/t 2/q 2/q 2/t 2/c
      y   o   u   r     r   e   c   e   p   t   i   o   n    &      h   e   a   r   t   l   e   s   s     l   e   t   t   e   r

    1/H 1/f 1/m 1/y 1/f 1/i 1/b   1/d 1/r 1/o 1/o   1/t 1/r 1/e 1/v   2/n 2/v 2/a   2/o 2/v 2/m 2/t   2/m 2/c 2/t 2/t 2/o 2/u
      S   u   n   b   u   r   y     w   i   l   l     g   i   v   e     h   i   s     l   i   f   e     f   r   e   e   l   y

## What was happening

- **The paper.** *The Standard* (London), Saturday 3 September 1892, no. 21,268, page 1, column 2 (`PERSONAL, &c.`).
- **The message** (`reading_1892-09-03.md`, restored with ordinary word spacing): "NOV I.—Queenie, your cold reception & heartless letter when I got home pierced my heart; may you have enjoyed B. party & dance; I heard you're quite the lady since you came out; don't play me false or for revenge; Sunbury will give his life freely; will wait."
- **Context.** A reproachful romantic appeal headed `NOV I.` (apparently an anniversary date, November 1) from a suitor signing himself *Sunbury* (a Thames-side parish in Middlesex / Surrey, southwest of London) to *Queenie*, reproaching her for her cold reception and heartless letter after her social debut (*"since you came out"*), urging her not to play him false or act out of revenge, and promising to wait.

## The key

Forty-one phase-tagged single-letter substitutions (`key.tsv`: 21 attested Atbash letters `1/a`–`1/z` and 20 attested arbitrary-alphabet letters `2/a`–`2/y`). `derive_key.py` recovers the dual-alphabet structure directly from ciphertext alone using only the repository's general `en-modern` order-4 LM and general English lexicon (`lang/lexicons/en.json.gz`), with zero cribs:

- **Stage 1 (Exhaustive affine scan):** Testing all 51 simple shifts and reversed-alphabet slides per word isolates Atbash cleanly as Alphabet 1 (`gain 70.76` vs runner-up `shift_+13` `17.91`).
- **Stage 2 (Joint EM + simulated annealing):** Optimizing Alphabet 2 together with per-word alphabet assignments over the full 38-word notice recovers all 21 Atbash mappings, 19 of 20 arbitrary Alphabet 2 mappings (40/41 total symbols = 100% of all multi-occurrence symbols), and 37 of 38 word assignments verbatim. The sole single-occurrence hapax `2/e` in `et` yields *be* under character 4-grams alone (`be false` is a frequent 4-gram) vs idiomatic English *me* (*"don't play me false or for revenge"*) in `key.tsv`.

## Slips of the print

One compositor slip (`slips.tsv`):
- `rivox` (`cvild` for *c[o]ld*, line 1): under Alphabet 2, *cold* enciphers as `rwox` (`c->r, o->w, l->o, d->x`). The compositor misread handwritten `w` as `iv`, setting `rivox` (verified crisp at 4x zoom).

## Transcription doubts

- All 185 cipher letters - read: verbatim as in `transcription_1892-09-03.txt`; checked: image (2x blind crop and 4x zoom), blind second transcription, decode. The first transcription and the completely blind second transcription agreed 100% on every single cipher letter across all five lines, confirming `rivox`, `otqqtc`, `kfcqu`, `wc`, and `mcttou` as printed.
- `NOV I.` (line 1, clear heading) - read: `NOV I.`; checked: image (4x zoom), blind second transcription, decode. Symmetric top and bottom serifs match the capital `I` in lines 2 and 3 (distinct from the angled-beak numeral `1` in adjacent notices), though the heading plainly refers to November 1, and it sits outside the ciphered body verified by decode.

## Remaining gaps

- One compositor slip `rivox` (`cvild` for *c[o]ld*, line 1) - blocker: needs-physical-access. The handwritten advertisement copy submitted to *The Standard* does not survive.
- Six plaintext letters in Alphabet 2 (`b`, `j`, `k`, `w`, `x`, `z`) and five in Alphabet 1 (`c`, `j`, `q`, `x`, `z`) do not occur in this notice - blocker: no-key-material. Completing all 26 entries of Alphabet 2 would require another notice by the same correspondent.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (1891-1894) for `Queenie`, `Hfmyfib`, and `otqqtc`; no other notice by this sender was returned.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of 3 September 1892; none share this key or sender.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription (100% agreement across all 185 cipher letters) plus 4x zoom of `rivox`, `otqqtc`, `kfcqu`, `wc`, and `mcttou`.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, and the web for *The Standard* 3 September 1892, `NOV I.`, `Queenie`, `Sunbury`, `ntfcqotaa`, and `otqqtc` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the Newspapers.com image URL (`409749294`), native full-page dimensions (`3835x5099`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1892 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: Stage 1 isolates Atbash (`70.76` vs `17.91`); Stage 2 joint EM+SA recovers 40 of 41 phase-tagged symbols verbatim from ciphertext alone (100% of multi-occurrence symbols; single-occurrence hapax `2/e` in `et` settled syntactically as `me`).
- `decode.py --check`: reproduces `decryption_1892-09-03.txt` and `validation.tsv` and confirms 37 of 38 cipher words (97.4%) and 183 of 185 units (98.9%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.18214` vs null mean `-7.31866`, sd `0.47648`, max `-5.33839`, `z = 10.78`, `p = 0.0002`).
- `docs/_replay.py standard1892nov1 --check`: reproduces with 0 unmarked differences (37/38 words, 183/185 units exact; 1 marked print slip `rivox` -> `c[o]ld`).
- `docs/_validate.py standard1892nov1`: verdict `pass` on `en-modern` (185 tokens, 41 types, score `-2.182`, random keys `z = 10.9`, shuffled refit `z = 11.0`, annealer power `-3.505`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.
