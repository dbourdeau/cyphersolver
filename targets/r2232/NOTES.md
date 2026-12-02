# R2232: Wolff to Princess Wilhelmina of Prussia, The Hague, 25 July 1801

Status: read (21 Sept 2026)

- **Record.** DECODE R2232, KHA The Hague, Wilhelmina Prinses van Pruisen (A32), inv. 192. Catalogue 222 (class A,
  rule-scored). DECODE: "Non-decrypted", 3 pp., homophonic, numerical, French. Pencil on the leaf: "A32 399".
  The three DECODE images are out of order: the letter runs P2 (opening "Madame!"), P3, P1 (closing, date, signature).
- **Key.** DECODE R2233, the same inventory number: Wolff's covering letter of 8 September 1801 ("La Haye ce VIII
  Septembre"), which sends "la clef ci-jointe" because his letter of 25 July had crossed a courier. The key is
  45 numbered rows, each with four consecutive values of one running sequence:
  `0 1/8 1/4 1/2 1 2 … 8 9 à a b c … n ô o p q r s t û u v w x y z a e i o u a`
  (row 15 = a b c d, row 44 = e i o u). A group is a row number with a superscript 1–4 (bare = 1) choosing the
  value in that row, so each letter has up to four homophones (a = 15, 14², 13³, 12⁴ …). DECODE's own note on R2233
  describes it exactly ("consecutive numbers not exceeding 45, each added with index numbers from 1 to 4"). Decoder:
  `decrypt.py` (value = S[N+k−2]).
- **Transcription.** Claude, from the DECODE scans (IMG_R2232_I15506–15508, rotated, cut into bands), `ct.txt`:
  1,065 cipher groups, 119 distinct, in words separated by the writer's commas and spaces. Clear-text passages
  (the openings, "Votre Altesse Royale", the formulas) are in the letter itself and kept in capitals in `ct.txt`.
- **How found.** The key record was the next DECODE number; the first test ("15, 15² 17³ 31³ 24³ 20⁴ 27²" =
  "à Berlin", signature 38² 45² 25³ 19² 18³ = W O [L] F F) worked, and the rest decoded on the first pass.
- **Slips.** A few groups decode one place off (superscript misread or miswritten): the signature's 25³ gives m for
  l, "bienfaisante" comes out "bie?gck" (27³ 19³ 15³ 22⁴ for n f a i), "subsistance" comes out "subsiston…", and
  "voué" is "vov". Readings are corrected in `reading.txt`; `decrypt_raw.txt` is the mechanical output.

## Reading

See `reading.txt`. A royalist named Wolff at The Hague writes to the exiled Princess of Orange in London, in cipher
"because of the importance of the matter". He is, he says, the author of a plan sent to her and to the King of
Prussia at Berlin in March or April 1798, when he was in the Hanseatic towns: a gathering of forces for a landing at
Le Havre and a bombardment of Paris, another landing in Holland, a corps attacking the IJssel while the rest operates
on the continent, the pacification of the country, a new way of commanding combined armies, "finishing with the wish
to be able to do as Coriolanus". Since the plan was made after the peace of Campo Formio and circumstances are alike
again (1801, the Lunéville peace), he offers his services to carry it out. He had offered the late Prince Frederick
(d. 1799) to bring several thousand men of the Swiss brigade with the best officers, by a letter sent the morning
of 14 September 1795, the day he was arrested; otherwise he would have entered British pay, and would not have
spent 39 months and 5 days in prison. He asks her to obtain for him the British government's half-pay from the day
of his arrest (he had 50 florins a month as quartermaster), or another relief, recalling her intercession for him
at Berlin in 1791. Her orders can reach him by the same channel "sans adresse, avec 3 marques ▽".

Unread or doubtful: two short passages in clear text were not transcribed word for word (marked "…" in `ct.txt`),
a few words after "proportionné" and "si j'ai le [c…]", and the end of the final group ("# 19 28", "en"). Wolff is
not identified further; the 1795 arrest and 39-month imprisonment would date his release to about December 1798.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py r2232` apply the R2233 key (decrypt.py's rule, group N.k = S[N+k-2]) to
`ct.txt` and compare it with `reading.md`, the three pages (P2, P3, P1) and the signature as one run, since reading.md
does not mark the page breaks. Clear text is kept on both sides as anchors; where ct.txt shortens a clear passage with
'...' (and for the closing formula, not in ct.txt) the reading's clear words are cut, so the alignment does not scatter
cipher letters over them. 205 of the 225 words of the reading in the cipher passages are the key's output (91.1%;
1,044 of 1,065 groups, 98.0%). The other 20 differed with no mark (only *[?cœur]* was marked): the slips listed above
(*Wo[l]ff* for womff, *bie[nfai]* for bieôgck, *subsist[ance]* for subsiston, *vou[é]* for vove), other one-letter
slips (*prin[c]e*, *pacificati[o]n*, *hom[m]es*, *[j]'ai*, *bes[o]in*, *[b]ritannique*, *si[n]cère*; *Frédér[i]c* and
*mérit[e]* beside a group the reading leaves out) and words the reading supplies where ct.txt has no group
(*j'étai[s] [dans les]*, *rassemble[ment]*, *[ne veux pas offusquer le mérite des]*, *[ou un] secours*,
*d[e moi] d[ans les]*, *pui[sse] [donner]*, *à la [bonne] cause*). Several of these fall at the end of a line of
ct.txt, which suggests the transcription dropped groups there; not checked against the scans. 23 brackets at 20 places
were added to `reading.md`, with a header note. No letter changed, and the replay now finds every difference marked.
`reading.txt` (deciphered parts in [ ]) is not bracketed. research/reading_audit/v2_score.py counts the new brackets as
holes: reading.md now scores plain 0.702, explicit holes 0.766 (was 0.833 / 0.896); the profile's reading_review carries the new figures (hole rate 0.079), still read.

## Prior work

DECODE status "Non-decrypted"; the key record R2233 is filed next to it with a correct description of the system,
but no reading was given on either record. No printed decipherment found. Key from the archive; read on the first
attempt.

**23 Oct 2026, verification 5 (plain bar; research/reading_audit/VERIFY5_BRIEF.md)**: reading.txt puts the deciphered parts in [brackets], which the scorers count as holes. Written out as reading.md with them in italics, wording unchanged: plain 0.833, explicit 0.896. reading.txt's spelling is lightly modernised (its header says so); not redone here. Rescored with research/reading_audit/v2_score.py (plain word-list share and explicit-hole share); both figures are in each entry's reading_review note. Keeps read.

**23 Oct 2026, v6 spelling check (research/reading_audit/v6_spelling_files.txt; REREAD_BRIEF step 3-4: no modern spelling in a reading)**: reading.txt and reading.md said the spelling was modernised lightly. Aligned with decrypt_raw.txt: the writer enciphered serai, aurai (future forms for the conditional), expédie and voye; these are restored for serais, aurais, expédiée, voie. Accents and apostrophes, which the cipher cannot carry, stay supplied; slips stay corrected; clear text as transcribed. Explicit holes unchanged (reading.md 0.896); keeps read.
