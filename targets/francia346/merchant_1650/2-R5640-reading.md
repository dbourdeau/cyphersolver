# R5640: Cardinal Francesco Barberini to Nuncio Ceva, Rome, April 1633 (AAV Segr. Stato Francia 346 f. 237v)

Graded reading, Jason Alan Merchant, updated 10 Dec 2026 after the cross-check by B. Dudout and the reply by D. Bourdeau in dbourdeau/cyphersolver#1650.

**Basis.**
- Digits: B. Dudout's transcription (Oct 2026). I have not compared them with the image.
- Key: Lasry, Megyesi and Kopal 2020, plus the code values in `ceva1632/cipher.py`.
- Rules: 6 is always a word separator (so "26" is not a null); 2x pairs are nulls; a lone 2 directly before 6 is a null.
- The parser treats every 3-digit code as a blank, so the proposed values did not steer the word breaks. On Lasry's four aligned letters (held out one at a time) it matched 0.988 of word boundaries and recovered 0.94 of codes. R5640 has many unseen codes, so expect lower accuracy here.

**No decipherment of this leaf survives. No word below is confirmed by one.** The raw line-by-line parse is in `3-R5640-line-by-line.txt`.

## Italian (graded)

Marks:
- plain = Lasry's key
- ᴬ = value already in the repository or in a 1632 decipherment
- ˢ = strong guess (several contexts plus alphabetical slot)
- ʷ = weak guess (one or two contexts)
- ᴱ = needs a one-digit emendation of the transcription
- [ ] = supplied, no digits
- <NNN> = open code

[…]ione della Savoiaʷ e de' suoi ministriʷ di ogni comodo che g[li] procura agli Hereticiʷ. Negli altri punti è beneᴬ che s'introduca la negotiationeʷ col ministerio di lei [or V.S.ᴬ], e che procurino *hinc inde*, a fine che non si tronchi nelˢ bel principio, perchéᴬ col parlare e discorrere si aggiustano spesso le cose, dove con non parlare si irritano gli animi e corrono alla rottᴱura. Il punto di Pineroloˢ sarà il più difficile; ma havendoˢ io detto a V.S.ᴬ tantoᴬ in questoᴬ proposito, non so che aggiungere. La paceᴬ universale haverˢebbe infinite difficoltà e lunghezze che potrebbono alterar le cose; peròᴬ quandoˢ si aggiustassero li due Reᴬ, sarebbe facile aggiustar gli altri. Quandoˢ peròᴬ i capi d'aggiustamentoᴬ fra li due Reᴬ non abbracciassero tuttiᴬ gli altri, di qui non si può dar nissun ricordo particolare a V.S.ᴬ, dipendendo questoᴬ dal fattoᴬ che è più notoᴱ a lei; [ma de'] <937> generaliʷ se ne sono dati tantoᴬ che bastano. Ondeʷ rimane che mi rimetta tuttoᴬ alla prudenza di V.S.ᴬ e di Mons.r [Bichi?]ʷ, a' qualiᴬ non mancaᴱ né la cortezza né zelo. Mons.r [Bichi?]ʷ <145> con una letteraˢ de' sedici che il Sig.rˢ Cardinaleˢ voleva veder la facoltà di [Be]ᴱnavides, e che V.S.ᴬ ne haveva trattatoᴬ con <317>, e che me ne haverˢ[eb]be dato parte; ma non havendoˢ io ricevuto lettereˢ da lei della suddetta data, non ho potuto saper niente della risposta del <317>.

Notes:
- "[…]ione" is "-ione" in the digits; "[exclus]ione" and "[un]ione" are both possible.
- "con una" before 718 is my reading of the residue that Dudout leaves unread ("condna"). Until that residue is settled, treat "lettera" there as unread, as Dudout does.
- That the Sig.r Cardinale is Richelieu, and that "[Be]navides" is Cristóbal de Benavente y Benavides (Spanish ambassador in France 1632-35), are inferences.
- 145, 317 and 937 stay open. The "noto" emendation does not dissolve 937.

## English

[…]ion of Savoy[weak] and of its ministers[weak], from every advantage it procures for the Heretics[weak]. On the other points, it is good that the negotiation[weak] be opened through your ministry, and that efforts be made on both sides, so that it is not cut off at its fair beginning. By talking and discussing, things are often settled; by not talking, tempers flare and run to a rupture. The point of Pinerolo will be the hardest. But having said so much to you on this subject, I do not know what to add. A universal peace would meet endless difficulties and delays that could upset matters. But if the two Kings came to terms, it would be easy to settle the others. If, however, the heads of agreement between the two Kings did not take in all the others, no particular instruction can be given you from here, since this depends on facts better known to you; of general ones[weak], enough have been given. So it remains for me to leave everything to the prudence of Your Lordship and of Mons.r [Bichi?], who lack neither courtesy nor zeal. Mons.r [Bichi?] <145> in a letter of the 16th that the Signor Cardinale [Richelieu?] wished to see the powers of [Be]navides, and that you had discussed it with <317> and would let me know. But not having received letters from you of that date, I have learned nothing of <317>'s answer.

## Proposed values and the #1650 cross-checks

Grades: **Plausible (strong)** = fits every context found and the code's number fits the alphabetical slot. **Plausible** = fits the few contexts found, nothing against it. **Open** = too few contexts or evidence against. None is Confirmed: no contemporary decipherment carries any of these values.

| Code | Value | My grade | Dudout cross-check (#1650, 10 Dec) |
|---|---|---|---|
| 99 | nel | Plausible (strong), new | Fits; 1 viable occurrence (L04), "99" re-checked on the image; replaces his unresolved 552/399 |
| 494 | quando | Plausible (strong) | Fits 2/2; "se" also fits, but "quando" sits between 493 questa and 495 quanto |
| 898 | lettere | Plausible (strong) | Fits (L21 "ricevuto lettere da lei") |
| 130 | Pinerolo | Plausible (strong) | Fits |
| 330 | Sig.r | Plausible (strong) | Fits (L19); his earlier 33 = gli there gives no sense |
| 458 | havendo | Plausible | Fits 2/2 |
| 480 | onde | Plausible | Fits idiomatically |
| 457 | haver | Plausible (strong) | Doubtful: L09 needs a finite verb, and L20 leaves "be" unexplained |
| 718 | lettera | Plausible (strong) | Fits, but the residue before it is unread, so the word is not read |
| 878 | heretici | Plausible | Plausible, needs re-segmentation with an extra null |
| 943 | ministri | Plausible | Plausible, needs an extra null; no conflict with 930 Mons.r |
| 448 | esser | Plausible (strong) | Not testable: no viable occurrence in R5640 (my evidence is 3/3 in Lasry 346/5) |

**On 457 = haver.** Both R5640 occurrences are followed by the letters "be" (L09 `457 6 08 37`, L20 `457 23 08 37`). I read them as a clerk's contraction, haver[eb]be = haverebbe, which is a finite conditional. That would meet both of Dudout's objections: "La pace universale haverebbe infinite difficoltà" and "me ne haverebbe dato parte". This is a suggestion, not a confirmed reading.

**On 457 haver before 458 havendo (Bourdeau's point).** Strict alphabetical order would put havendo before haver. My other guesses show the same pattern: 448 esser, 449 essendo, and 457 haver, 458 havendo, 459 havuto. If those pairs hold, the clerk listed the infinitive first and its derived forms after it, as a headword with sub-entries. Every value in those pairs is my own guess, so this is not independent evidence, only a consistent pattern. A decipherment using any of these codes would settle it.

## New values from other 1633 letters (added 10 Dec)

These come from three more letters of Francia 346 read with the same key. The digits are the repository's machine transcription (prabal-rje), not checked by a person. None of these letters has a surviving decipherment.

| Code | Value | Grade | Evidence |
|---|---|---|---|
| 757 | Casale | Plausible (strong), new | R5652 f. 303r "peggio che ~ resti in mano de' medesimi Francesi et <953> de' Veneti"; R5646 f. 268r "cavar fuori di ~ i Francesi et di <953> i Veneti"; 7xx holds several C-words (749 Commissarii; my guesses 737 Cattolico, 747 Confessore, 777 Créqui), but 7xx is not strictly alphabetical (Casale would sort before Commissarii), so the slot is weak support |
| 953 | Mantova | Plausible (strong), new | Paired with 404 Veneti in both passages above; M slot after 951 Madrid |
| 175 | Regina | Plausible, new | R5648 f. 279v "l'infermità della ~"; R5646; R slot 171-197. "Regina Madre" (Marie de' Medici) is an inference |

## Best next check

A later letter of the dossier that has a decipherment (R5626 f. 155, R5630, R5655) and uses 494, 457, 458, 99, 130, 330, 757 or 953.
