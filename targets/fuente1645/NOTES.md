# The Marquis of La Fuente to the Count of Peñaranda, Venice, 29 December 1645: cipher postscript (catalogue 6173)

Status: in progress, files filed (20 Dec 2026, from issue #1635 by bdudout, Brice Dudout). The contributor's transcription of the
cipher, the 1645 key with its freeze, the blind reading and the transcription of folio 10 are now in this folder (section "Files filed
by the contributor"). They have not been re-checked by another reader here, and catalogue 6173 stays until the write-up.

Archivo Histórico de la Nobleza, Toledo, Archivo de los Duques de Frías, FRIAS,C.28,D.1 (PARES 3964726). Gaspar de Teves,
Marquis of La Fuente, Spanish ambassador at Venice, to Gaspar de Bracamonte, Count of Peñaranda (plenipotentiary at
Münster), Venice, 29 December 1645: a clear letter (news of Candia and Constantinople) dated at the foot of frame 11 right,
then a cipher postscript of numbers with signs and marks, three lines at the foot of frame 11 right and on frame 12 left
above the signature (sides 8-9). Catalogue 6173 (vetted 8 Dec 2026) lists it as open: the vetting found the period readings
of the 15 and 22 December letters of the volume but "no matching clear text in the nearby images reviewed" for this one.

## What the contributor reports (issue #1635, 9 Dec 2026)

- The plain copy of the postscript, in the hand of Peñaranda's secretariat, is on the next folio, numbered 10 (frame 13,
  right page): "Despues de hauer escrito a V.E. me auisa un amigo que en las ultimas cartas que se han recibido de Paris
  escriue el embaxador que en quanto a la Paz no halla mayor disposicion..." (Barberini benefices, Contarini's ships and
  levies).
- On 28 Oct 2026 his agents read the postscript blind with a key of the 1645 "cifra general" (K1 family), frozen before the
  plain copy was opened: 119 of 127 words by sense, 107 of 127 identical to folio 10; the differences are copyist
  paraphrases (noticias / ultimas cartas; comisarios / Diputados) and eight codes then unknown. His files (transcription,
  key, blind reading, freeze) are not attached to the issue.

## Checked here (round 32, 9 Dec 2026)

- Frames 11, 12 and 13 of PARES 3964726 fetched (2,457 px) and looked at. Frame 13 right is folio 10 (numbered "-10-" at
  the top right): a plain text beginning "Despues de hauer escrito a V.E. me auisa vn Amigo q en las Vltimas cartas q se han
  r[ecibi]do de Paris escriue el embax[ad]or que en q[uan]to a la Paz no halla mayor disposicion", with "Barberinos" and
  "Beneficios eclesiasticos" further on, "Contarini no escriue" and "naues" in the lower half, and at its foot "Venecia 29
  de Dic[iembr]e" with a signature. So the postscript has its plain copy of the time in the same unit, as he says, and
  the catalogue's "open" does not hold. Outcome when filed: read from existing decipherment.
- Not done here: the cipher was not transcribed, the copy not transcribed in full, and the contributor's blind reading not
  seen, so his 107 of 127 cannot be checked. Whether the copy covers the whole postscript (both cipher sides) is to be
  checked group by group.

## Files filed by the contributor (20 Dec 2026, Brice Dudout with Claude agents)

What issue #1635 asked for, as filed. All text, no image; the originals are on PARES 3964726 frames 11-13. Class stays `not read`: the plaintext is the plain copy of the time on folio 10, and no `reading_review` is recorded or claimed.

- `transcription/postscript_cipher_v2.txt` (also `_v0`, `_v1`): the cipher postscript, 16 lines, 327 tokens (frame 11 right, lines 1-3; frame 12 left, lines 4-16). Three successive transcriptions by the same agents; v2 has corrections made after zooming (lines 1, 6, 8, 11). **Which version fed the blind reading is not recorded.** The headers read "Venecia 2? de 8bre 1645": the date was misread; the frozen files are left as they were, and the date is 29 December as the maintainer confirmed. `SHA256_original_names.txt` gives the hashes of the three versions under their original names.
- `key/KV.tsv` (SHA-256 `1386288c3916deb19b842d35e8f55066db017a8ba8cd7e70edbfeba48bc35fac`, in `key/KV.sha256`): the key frozen on 28 Oct 2026 before the held-out lines were decoded or the plain copy was opened. It is the Spanish "cifra general" table of the K1 family (Rome 1643-45, a folder of ours that is not in this repository, SHA-256 `08fd8533...` as recorded) plus 11 additions drawn from cipher lines 1-8 only (`key/KV_additions.tsv`, with the words that justify each). `key/KV2_codes_post_gel.tsv` and `key/KV2_documented_after_clear.tsv` (KV2) are the corrections and codes learned **after** comparison with folio 10 (147 embaxador, 206 Papa, 215 Paz, 235 quanto, 300 todo, 304 V.E., 658 estado...); they are in sample and entered no count below.
- `reading/LECTURE-VENISE.txt` (hash in `LECTURE-VENISE.sha256`): the blind reading, written before folio 10 was opened. Notation: [sure by sense] / {probable} / ‹unresolved code›.
- `reading/folio10_plain_copy_transcription.txt`: our transcription of the plain copy on folio 10 (frame 13 right), read after the blind reading.
- `transcription/control_letter_22nov1645_7lines.txt`: seven cipher lines of a second letter of the volume (La Fuente to Peñaranda, Venice, 22 Nov 1645, frame 43), decoded with KV2: it gives "... tenido un criado mio cierto disgusto con un noble, embio luego al punto el embaxador a ofrecerme su [214] y su casa ...", the same words as the plain copy on folio 42. KV2 contains values learned from folio 10, so this is a check on another letter, not a measure.
- `validation/`: scripts and outputs of the check on the held-out lines 9-16.
- `replay_fuente1645.py`, `SHA256SUMS`.

### What was counted

- **Blind reading against folio 10.** 127 words; 8 unresolved codes, so **119 of 127 (93.7%) read by sense**, which is below the 95% rule; **107 of 127 identical** to the plain copy (original count; an in-order word alignment by `replay_fuente1645.py` gives 106). The differences are copyist paraphrases ("noticias" for "ultimas cartas", "comisarios" for "Diputados") and the eight codes, which folio 10 then identified. The reading was made by sense, so this count cannot be re-run by a script.
- **Check on the held-out half.** Lines 9-16 (164 tokens, 150 covered by the key in the recorded run; `replay_fuente1645.py` counts 165 and 151 on v2, so the run used an earlier version of the transcription) were set aside before any computation; values taken from them (23, 60, 2, t) were left out of KV. Against 200 control keys whose values were permuted inside each class (letters, syllables, codes; seed 1645), trigrams per character -2.184 against a best control of -2.981 (met) and lexical coverage 0.885 against 0.846 (met); with words of 4 letters or more, 0.304 against 0.159 (met). This is the criterion of the folder's own protocol (`PROTOCOL.md`, SHA-256 `bd0a428f1338c4cd07a0e4af8da7daefc883d135ca3262099a564f221d1be155`, French, not filed), **not** the 0.85 and +0.30 rule of the repository; it is a check of the key on the cipher, not an agreement with the plain copy.
- **Deviations, stated.** A first run permuted values across classes, against the protocol; it gave lexical coverage 0.885 against a best control of 0.937 (**fail**) and 0.304 against 0.676 for words of 4 letters (**fail**); the corrected run is above, and the first outputs are filed (`validation/run1_*`). The raw K1 decoding of lines 9-16 was shown once before the freeze. The freeze is local only (the convention of #1014 was not met); the corpus used for the lexicon and trigrams is not kept, so `validation/validate.py` cannot be re-run here. Model readers only, no human second reader.

## Remaining gaps

- no second reader has checked the transcription of the cipher (frames 11 right, 12 left) or of folio 10 (frame 13 right), and which transcription version (v0, v1 or v2) fed the blind reading is not recorded
  - blocker: workable; images online on PARES 3964726 (frames 11-13); a second reader of those frames would settle the doubtful signs

## Escalation

- [x] siblings: the 15 and 22 December letters of the volume have their own period readings (catalogue vetting); seven lines of the 22 Nov 1645 letter decoded with KV2 agree with its plain copy (`transcription/control_letter_22nov1645_7lines.txt`)
- [x] clear-pages: folio 10 (frame 13 right) is the plain copy of this postscript (contributor; seen here); transcribed in `reading/folio10_plain_copy_transcription.txt`
- [x] known-keys: the contributor's 1645 cifra general key (K1 family) is filed as `key/KV.tsv` with its freeze (20 Dec 2026)
- [n/a] print: a plain copy of the time is in the unit itself
- [n/a] key-rebuild: not needed; the key and the plain copy are aligned (KV2 holds the codes learned from folio 10)
- [x] retry: blind reading compared with folio 10, 106-107 of 127 words identical, 119 of 127 by sense (section "What was counted")

## Transcription doubts

- which of the three cipher transcriptions (v0, v1, v2) fed the blind reading is not recorded; v2 has corrections after zooming on lines 1, 6, 8 and 11, and the recorded held-out run counts 164 tokens where v2 has 165
- the headers of the transcription files read "Venecia 2? de 8bre 1645": a misreading of the date, which is 29 December (frozen files left as they were)
- eight codes were unresolved in the blind reading; folio 10 then identified them (KV2, after the comparison)

## Sources

- PARES 3964726, frames 11-13: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3964726
- Issue #1635 (Brice Dudout, 9 Dec 2026): https://github.com/dbourdeau/cyphersolver/issues/1635
