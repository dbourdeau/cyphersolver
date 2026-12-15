# Rosamonde 1915: blind whole-word plates of 2 Dec 2026 (rosamonde-mots-0212a, -0212b)

Brice Dudout, with Claude Opus 5.5 agents. Relecture aveugle mots entiers, Brice Dudout, planches rosamonde-mots-0212a et -0212b.

**How the plates work.** Each question shows one whole cipher group framed on its line of the JACAR form (the lines
above and below visible) and enlarged. Brice types the group as he reads it. No plaintext, no gloss and no proposed
value is shown. The targets are the doubtful groups: those whose decryption does not give the established reading,
and those the two readers transcribed differently. Hidden controls are certain groups, presented the same way and
mixed in. The rule was written and hashed before the pages were built: `REGLE-MOTS-0212.md`, sha256
`3b568e16d99310dbff16ffbd8784e9c3da5ffa01ccf0d7545e08caefb5e72481` (`REGLE-MOTS-0212.sha256`). It is in French and
is committed verbatim, so that the hash still checks. It was applied with no amendment. The key is unchanged.

**Controls.** Plate a (1915, 59 targets): **6/7** (one control missed, 11 Mar 1915 G13, `l` typed for `e` in
the first letter). Plate b (May 1916, 51 targets): **7/7**. The threshold is at most one missed control per plate, so both
plates are validated. They are judged separately.

**Files.**
- `reponses-rosamonde-mots-0212a.json`, `-0212b.json`: Brice's answers as exported by the plate (q number → typed group).
- `DEPOUILLEMENT-0212.md`: the scoring, target by target (in French). Columns: plate, question, telegram, group,
  outcome (R1–R7 of the rule), reference group, Brice's answer, what the key gives before and after, the established
  reading, the group kept, and a note.
- `groups-1915-0212.tsv`: the 20 cipher groups of 1915 whose correction is applied in this pull request (outcome R1).

No JACAR image or crop is committed; the plates' vignettes stay on a local server.

**What this pull request applies (1915 only).** Brackets fall where Brice's blind reading of the group, deciphered
with the key unchanged, gives the established reading (R1):
17 Feb *of*, *again*; 20 Feb *answer*; 21 Feb *thanks*; 25 Feb *off* ("throw off Yung"), *trouble*, *and*, *going*;
3 Mar *Answer*; 9 Mar *Joy*, *going*, *am*, *eagerly*, *call*, *this*, *morning*; 10 Jun *send*. The brackets are fewer in
26 Feb *intens[e]*, 9 Mar *yest[er]day*, *thank[s]*, 25 Feb *h[i]m* (m now read).

**What it does not apply yet: 11 words are under review.** The scoring also flags 11 words. They are not changed here.
They go to a new blind letter-by-letter plate, which is being prepared, and they may change after it:
- 4 words where Brice's reading departs from the group at a position that was not in doubt (R4). The scoring would make them
  {probable}: 25 Feb *sacrificed* (last letter read "el"), 10 Jun *write* (one letter fewer), 11 May 1916 *cable*,
  12 May 1916 *yourself*.
- 7 words where the two readers disagreed and Brice chose the other reader's variant. That variant does not give the
  word, so the word loses the support of the reference transcription (R3: the reading stays as it is, and the gap is noted):
  12 Mar *Korea*; 25 Feb *throw* in "I could throw"; 4 May 1916 *devoted*; 11 May 1916 *have*; 12 May 1916 *once*,
  *done*; 13 May 1916 *tell*.

Plate b (May 1916) makes no word sure. Most of its answers confirm the letters of the form that the 1916 emendation
table already records. The May 1916 telegrams stay decoded, not read.

## Letter-by-letter plate rosamonde-lettres-0212 (2 Dec 2026): the 11 words settled

Brice Dudout, blind, one sign per question: the sign framed on its line, then isolated and enlarged, with options that
are letter shapes of the same hand taken from sure groups (no plaintext, no value shown). The rule was hashed before any
answer: `lettres-0212/REGLE-SELECTION.md`, sha256 `7f8d94121bbd44daba7aa2d8613d911e0970115328c8baa1445ba8a7c5618d59`
(`lettres-0212/REGLE-SELECTION-v2.sha256`; in French, verbatim). The plate had 12 targets and 3 hidden controls. **Controls: 3/3.** The scoring is
`lettres-0212/DEPOUILLEMENT.md`, Brice's export is `lettres-0212/reponses-rosamonde-lettres-0212.json` (shape numbers
only; the shape-to-letter key stays private), and the letters are in `lettres-0212/groups-lettres-0212.tsv`.

- **Sure:** *sacrificed* (25 Feb 1915) and *cable* (11 May 1916), whose letters are confirmed; *Korea*, *have*, *once*,
  *devoted*, *tell*, whose reference letter is confirmed.
- **Probable:** *throw* in "I could throw" (25 Feb 1915: Brice chose h, not l), *done* (12 May 1916: a, not o) and
  *yourself* (12 May 1916: v, not o). *write* (10 Jun 1915, one letter fewer on the whole-word plate) was not on this
  plate and is marked probable as well.
- *husba[nd]* (4 May 1916): Brice chose e, not c; the word stays supplied.

The net effect on the established reading is zero. Over all 22 telegrams there are 355 sure words, 4 probable, 108 with a
supplied letter and 10 unread, and the share read as sense is unchanged (97.9%).
