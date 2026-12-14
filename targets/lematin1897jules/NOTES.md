# Le Matin, Petite correspondance, the JULES notices of 21 and 23 May 1897 (catalogue 9661, 9662)

Status: read (2026-12-14). Key: Caesar shift of 1 (plain a = cipher b); decipher by moving each letter 1 back. Origin of the key: recovered here from the ciphertext (see How the key was found).

Source: *Le Matin* (Paris), page 4, *Petite correspondance* column, Gallica facsimiles (views f4 fetched from
openapi.bnf.fr IIIF). Images: Source gallica.bnf.fr / BnF (not included here).

| catalogue | date | Gallica | cipher words | sure | probable | unresolved |
|---|---|---|---|---|---|---|
| 9661 | 1897-05-21 | [bpt6k5570564](https://gallica.bnf.fr/ark:/12148/bpt6k5570564) f4 | 8 | 8 | 0 | 0 |
| 9662 | 1897-05-23 | [bpt6k557058w](https://gallica.bnf.fr/ark:/12148/bpt6k557058w) f4 | 9 | 9 | 0 | 0 |

Total: 17 cipher words; 17 sure + 0 probable of 17 cipher words, 0 unresolved; share read 1.0.

## Notices

### 9661, 1897-05-21

As printed: JULES. — Reçu télégrammes, merci [[nb]] [[hsboef]] / [[(b)jnff]]. Je ferai mon possible pour [[efnbjo]], mais / (r)edoute fort empêchement. Dans tous les cas, / [s]erai [[mjcsf]] [[tbnfej]], [[ejnbodif]] et [[mvoej]].

Reading: JULES. — Reçu télégrammes, merci **ma grande aimée**. Je ferai mon possible pour **demain**, mais redoute fort empêchement. Dans tous les cas, [s]erai **libre samedi, dimanche** et **lundi**.

English: JULES. — Received telegrams, thank you my great beloved. I shall do my best for tomorrow, but much fear a hindrance. In any case [I] shall be free Saturday, Sunday and Monday.

### 9662, 1897-05-23

As printed: JULES. [[Nb]] [[difsjf]] bien entendu pour [[efnbjo]] / [[ejnbodif]] deux et demie et [[ejofs]]. [[Mvoej]] [[ejofs]] / et [[upvkpvst]] [[ubjnfs]].

Reading: JULES. **Ma chérie**, bien entendu pour **demain dimanche** deux et demie et **dîner**. **Lundi dîner** et **toujours t'aimer**.

English: JULES. My darling, agreed for tomorrow Sunday, half past two and dinner. Monday dinner, and always love you.

## Notes

- How the key was found: the 23 May notice has ejofs twice and the 8-letter ejnbodif after efnbjo next to 'bien entendu pour'; moving every letter one back gives diner, dimanche, demain, and the whole of both notices then reads with no change. No plaintext and no existing key was used.
- Dates: 23 May 1897 was a Sunday, yet the notice says demain dimanche: it was written on Saturday 22 May and printed on the Sunday.
- Margin letters on 21 May: the drop cap J of JULES is missing and three small letters stand in the left margin (J, b, r). They are the first letters of lines 1-3 displaced by the compositor: b completes bjnff (aimée) and r completes (r)edoute; the s of (s)erai on line 4 is lost (a dot remains). These are shown in round brackets in the transcription; [s] is restored clear text, not cipher.

## Checks

- Two independent transcriptions from the facsimile (this session; a second agent working blind from the same images), compared letter by letter. Doubts: h/b in hsboef, c/e in mjcsf, the displaced margin letters of 21 May (see Notes). None changes a reading.
- `python decrypt.py`: the key reproduces every key-output column (no mismatch).
- Witness (lexique_fr without inflected or elided forms): the cipher words under the 25 other Caesar shifts and under Atbash give 0 % lexicon words, against 94 % for shift 1.
- Hostile re-read: separate agent, 14 Dec 2026: no transcription or decryption error in 17 words; reading accepted; only target-specific check lines asked for, applied.

## Prior art

Catalogue vetting (Dec 2026) found no reading in DECODE, Cryptiana, Lasry's keys, HistoCrypt or Cryptologia. HistoCrypt 2024 (Müller and co-authors) covers *Le Figaro*, not *Le Matin*. No open PR or issue on these notices (checked 14 Dec 2026).
