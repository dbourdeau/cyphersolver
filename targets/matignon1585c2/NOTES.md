# Matignon's Cipher-2: despatch to Henri III, April 1585 (BnF fr. 15569 ff. 128r-131r)

Status: in progress. Contemporary decipherment (f. 133); table checked against Tomokiyo, not validated by our own bar. Class: not read (decoded, not read). Method: key recovered based on adjacent plaintext (the contemporary decipherment on ff. 133r-v of the same volume), then checked against a published table. This is not a new reading: the letter was deciphered at the time and Satoshi Tomokiyo had published the table.

Credit: Satoshi Tomokiyo (Cryptiana, page henryiii: "Matignon's Cipher-2", reconstructed from f. 131), who identified the letter, its decipherment on f. 133 and the cipher, and whose table is checked here; BnF / Gallica (Français 15569, `btv1b9063781r`) for the images; the contemporary decipherer of f. 133.

## The document

BnF, Département des Manuscrits, Français 15569, Gallica `btv1b9063781r`, views 135 (f. 128r) to 138 (f. 131r): Jacques de Matignon, Bordeaux, to Henri III, April 1585, seven pages mostly in cipher. Four lines of clear open f. 128r ("Il avoit pleu a vre Ma(jes)té m'escripre qu'elle envoiroit ung commandement aux tresoriers de france..."), then cipher; ff. 130v and 131r mix clear and cipher. The decipherment is on ff. 133r-v (views 140-141), same incipit, endorsed "du dechiffrement, avril 1585"; it renders the cipher portions only. f. 132 is another letter. No image is included here; the Gallica views are the source.

## The cipher (observed)

A homophonic substitution, mostly two signs per frequent letter (figures, the roman `ix`, letter-like signs), with word signs (Tomokiyo: Roy de Navarre, par, pour, que, votre). Words are not divided. The working transcription uses 115 distinct labels over 2,786 tokens; 55 labels are in the observed table (26 sure, 13 probable, 16 uncertain). Homophones in pairs for a c e i l m n o p r s t u.

## How it was done

1. Prior art by script (catalogue.json, research/leads.json, targets/*/NOTES.md, `gh pr list` and `gh issue list` on "15569" and "Matignon", 18 Dec 2026): no catalogue entry, target or pull request on fr. 15569. Other Matignon targets cover fr. 15567, 15568, 15570-15573.
2. Protocol written and hashed before any transcription (SHA-256 `6f91b12e6f4cbd1f3236190ac0431bdf3882b588556cb2d58ccdb75d99b8046f`, 18 Dec 2026, 23:03): f. 129v held out; one measurement; criterion character agreement >= 0.85 and >= best of 200 shuffled tables + 0.30; word agreement reported, not decisive; Tomokiyo's table to be opened only after the freeze.
3. Two independent sign transcriptions (two Claude Sonnet sub-agents, readers A and B; 50 anonymised three-line crops; a shared label legend; neither saw f. 133 or Tomokiyo's table). 128 lines, 2,716 signs compared (the calibration crop excluded): agreement 0.917, 0.937 after harmonising the names of signs outside the legend; 170 disagreements kept.
4. The clear of f. 133 read separately by a third reader who never saw the cipher (58 lines, 45 unreadable and 59 doubtful words): `clear_f133_readerC_v2.txt`. This is a model's reading of a hard, abbreviated secretary hand and is the weak point of the measure.
5. Starting key by hill climbing on f. 128r against the clear (score 401 against 77-90 for two failed starts and a shuffled cipher), then Viterbi alignment re-estimated on ff. 128r-129r and 130r-131r (reader A): 2,094 signs aligned to a letter, 84% on the majority value of their sign.
6. Table and key frozen (SHA-256), then f. 129v decoded once. Tomokiyo's table opened after that.

## Freeze: local only

The convention of pull request #1014 (the freeze manifest must have left the machine before the measurement: a pushed commit, an RFC 3161 timestamp or a hash posted in an issue) was **not respected**. The hashes were written to local files only (18 Dec 2026: transcriptions 23:37, clear of f. 133 23:42, table and key 23:48) and the first public appearance is this pull request. The measurement is therefore a locally frozen protocol, not a verifiable pre-registration. `freeze_local.sha256` lists those hashes under the file names of this folder (the content is unchanged). The order Tomokiyo's table was opened in (after the freeze) rests on our word alone.

## Holdout (f. 129v, one measurement)

- Reference: the clear of f. 133 between the end of block 1 (R29) and the start of block 2 (V09): 489 letters, 126 words.
- Character agreement 0.675 (reader A), 0.685 (reader B). 200 shuffled tables (seed 1585): maximum 0.266, mean 0.205. Words found exactly: 59 of 126 (47%).
- **The pre-registered bar (>= 0.85 and >= best shuffle + 0.30) is not met**: the margin over the shuffled tables holds (+0.41), the absolute threshold does not. The page is spent; it is not re-measured.
- The decode of f. 129v reads as French in places (*les catholiques ... dans les villes ... de sa religion ... tenir la main ... a les contenir ... je crains me rendre suspect ... placarts ... le chateau trompete ... la confrairie quils avoient mis sus ... si impudens*). Likely causes (analysis, not measured): the reference is a noisy model reading of an abbreviated hand; the contemporary decipherer summarises and abbreviates; the word signs are not modelled; transcription errors (6/b, q/p).
- `replay_129v.py` applies `key_6pages.json` to `transcription_working.txt` and reproduces the decode of f. 129v and both agreement figures (0.6748, 0.6851). It does not replay the 200 shuffled tables (that code was not kept; the result is in `holdout_129v.json`).

## Against Tomokiyo's table

Opened on 18 Dec 2026 after the freeze. Confirmed (sign = value, aligned count): a ſ 3 · b 4 · c + L · d q · e f g · f SS · g S · i 30 7 · l 6 12 DR · m c U43 UGL · n tz m · o 15 BS · p 18 o · r J 80 · s k ix · t d 2 · u C n · x T (34 sign/value pairs).
Word signs: *pour* (UOB, o barred) and *votre* (B with a flourish) fall where the clear has those words (6 and 5 of 5 cases checked); *que* (A) plausible; Roy de Navarre (·9·) not separated from `g` by our readers.
Differences: our `6` mixes Tomokiyo's 6 (l) and b (d); our `q` mixes q (d) and Tomokiyo's p-like h (transcription divergences, not value divergences).
**X divergence:** Tomokiyo places X under l; our barred X (`UXB`) aligns to s, 7 of 7. To be reviewed on the image.
New, probable (absent from Tomokiyo's table, to be reviewed): `a` = b (7/7), `///` = r (8/8), bold b = i (3/5).

## Files

- `transcription_readerA.txt`, `transcription_readerB.txt`: the two independent sign transcriptions (crop ids, not page lines). `transcription_working.txt`: reader A with B's variant as `<A|B>`, by page and line. `reader_disagreements.tsv`, `label_harmonisation.json`.
- `clear_f133_readerC_v2.txt`: transcription of the contemporary decipherment (model reading, noisy).
- `alignment_6pages.json`: sign-to-clear alignment of the six training pages. `table_observed.tsv`: 55 labels, value, share, other values, unaligned count. `key_6pages.json`: majority value per label (the frozen key).
- `holdout_129v.json`: the single holdout measurement. `decryption.txt`: unedited output of the key on the transcription. `replay_129v.py`.
- `SHA256SUMS` (every file here), `freeze_local.sha256` (the local freeze of 18 Dec 2026).

## Remaining gaps

- word signs (que, pour, votre, Roy de Navarre, par) are not modelled; the decode gives letters where the clear has a word - blocker: open-codes; the key has letter values only, the word signs are confirmed by position for pour and votre.
- the reference clear of f. 133 is a model reading with 45 unreadable and 59 doubtful words - blocker: illegible; a human or high-magnification reading of f. 133 is needed before the 0.675 can be judged.
- 170 reader disagreements and the X/l divergence are not arbitrated on the images - blocker: workable; arbitration on the held-out page is closed because it was measured.
- 16 uncertain labels (1-2 occurrences each) and the four proposed homophones rest on 3-8 alignments - blocker: too-short; too few occurrences in seven pages.

## Escalation

- [x] siblings - f. 132r (view 139) read: another letter of April 1585; the other Matignon ciphers (Cipher-1, fr. 15568; Cipher-3, fr. 15571-15572) are other systems and were not applied.
- [x] clear-pages - ff. 133r-v are the decipherment; incipit compared with f. 128r on the image.
- [x] known-keys - Tomokiyo's table for this cipher compared value by value after the freeze.
- [ ] print - no printed edition of this letter searched beyond Tomokiyo's page and the repository; not done.
- [x] key-rebuild - key built by hill climbing and Viterbi alignment on six pages, majority value per sign.
- [n/a] retry - no reading to retry: the key was not re-fitted after the single holdout measurement, by protocol.

## Transcription doubts

- barred 6 versus B-tilde (19 disagreements) - read: 6 = l (41), d (14); checked: image (crops read by two readers, no enlarged review), decode; Tomokiyo has two neighbouring signs 6 and b.
- q versus looped cross (11) and q versus p-like h - read: q = d (36), h (9); checked: image (crops read by two readers, no enlarged review), decode; Tomokiyo's h is a p-like sign with an ascender.
- S versus simple ß (11) - read: S = g (11 of 23, uncertain); checked: image (crops read by two readers, no enlarged review), decode; unresolved.
- f versus J (10) - read: f = e, J = r; checked: image (crops read by two readers, no enlarged review), decode; values differ, so the disagreement shows in the decode.
- barred X (`UXB`) - read: s (7 of 7); checked: image (crops read by two readers, no enlarged review), decode; Tomokiyo has X under l, to be reviewed on the image.
- word signs UOB, B, A, ·9· - read: pour, votre, que (plausible), Roy de Navarre (not separated from g); checked: image (crops read by two readers, no enlarged review), decode; confirmed by where the clear has those words.

## Limits

Two readers of the same model (agreement may overstate accuracy); no human second reader; no high-magnification review; the clear read by a model; the freeze is local only; one page measured once and the bar not met. The table is **not validated by our own test** and no `reading_review` is recorded (none is claimed).

Prepared with Claude agents.
