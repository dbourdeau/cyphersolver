# ross1570: John Leslie, Bishop of Ross, to the Duke of Norfolk, Chatsworth, 11 October [1570] (BL Cotton MS Caligula C III f. 474)

Status: **read in part** (76.8 % of the characters sure, under the 95 % rule). **Neither the cipher nor the key is new.** Tomokiyo already identifies this letter (his f. 515) as written in the Norfolk Cipher, with the same key as BL Cotton Caligula C II ff. 66-75 (his words: "Undeciphered; partial decryption on the first line. The key is the same as that of C II (the Norfolk Cipher), f.66-75"), and the content is already printed: Froude, History of England, vol. 10, pp. 120-121 (from SP 53/5) and CSP Scotland III no. 521 (Boyd, 1903). Our key was recovered independently by an AI reading (Fable 5.2, which did not know his key) and matches the published key on all 21 letters. **What we add, modestly:** the first complete decipherment of f. 474 itself, which Tomokiyo notes as undeciphered (an AI reading, read in part); its pre-registered validation against the contemporary clear copy f. 102: M = 0.8615, best of 200 control keys 0.0615 (passes, small margin on the absolute threshold); and four nomenclator codes absent from his key (below). Catalogue 933 (Planta 1802 item 224).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (L'Europe chiffrée), with Claude agents. **The key and the reading were made by Claude Fable 5.2 through the API, as an independent AI reading, and have not been checked by a person.** A person (Brice Dudout) checked only the shape of some doubtful signs (Sign checks below).

## Source and credit

British Library, Cotton MS Caligula C III f. 474 (old foliation 515), cipher letter with a partial interlinear decipherment of the time on line 1. The scans are British Library images used privately: **no image, crop or derivative of the BL, and no DECODE image, is in this repository.** Only the transcription, the key, the reading and the measurement are given here.

The clear copy used for the validation is Cotton MS Caligula C III f. 102r-v ("Another copy of the same", in Boyd's words), read from private zooms; its transcription is in `validation/v3/CLAIR-*.txt` and `CLAIR-CONSENSUS.json`. The other clear copy Boyd cites is SP 53/5 (not used).

## The document and its date

A report from Ross at Chatsworth to Norfolk: Mary has dealt privately with Cecil, who promises to be her friend and gives advice on how to win Elizabeth's favour; Cecil and Mildmay confer on the articles; the court's answer is expected "this Tuesday"; Ross is sounded on a marriage of Mary to the Earl of Angus and declares she will never marry a Scotsman; Cecil has told him in secret that he could like well of Norfolk's marriage but it is not the time to speak of it; Ross will work to bring Cecil and Norfolk together. Closes "at Chatsworth the xi day of October".

**Date.** The endorsement reads "xi Octobris 1575" and Planta prints 1575; Norfolk was executed in 1572, so that year is wrong. The text names Cecil and Mildmay at Chatsworth with Mary, which fits October 1570 (CSP Scotland III no. 521 brackets 1570). The clear copy f. 102 carries a marginal date "xjmo Octob. 1571". The internal calendar ("this Tuesday", "Friday") fits 1570 best (11 October 1570 old style is a Wednesday), but that is an indication, not a proof. The year is not settled here; 1570 is the working date.

## System (key.tsv)

- **Simple substitution of letters**, about 22 letter values, a few homophones (w for a, p/pw for u/w, T for w), and two nulls (W, B; g between doubled letters).
- **A small nomenclator of 14 one-sign codes**: and, the, to, in, I, me, he, your, but, quhilk, the Queen of Scots (D), the Queen of England (V), Cecil (K), the Duke of Norfolk (a sign read N). **All codes are classed probable** in the reading, since no key of the time was found; the clear copy confirms several after the measure (below).
- No word division. Language: Scots English of the 16th century (sal, uas, quhom, fra, ueil).
- 23 lines, about 1,420 characters.

### Comparison with Tomokiyo's key (made when preparing this PR, after the reading and the measure)
Tomokiyo's key for the Norfolk Cipher is quoted in `targets/norfolk1570/NOTES.md` (BL Caligula C II ff. 66-75, cryptiana mary.htm); his page says f. 474 (his f. 515) uses the same key. Hand comparison of our key.tsv with it, by shape and value (his list gives shapes in words, so the matching is by hand and unchecked on the images):

- **Letters: 21 agree, 0 disagree** (a, b, c, d, e, f, g, h, i, k, l, m, n, o, p, r, s, t, u, x, y). One match is softer: his p is the digit 2, ours is a small z. We also have a homophone T = w that he does not list (he has no w).
- **Nulls:** g agrees. Our W and B are plausibly his "o-circumflex" and barred b nulls, but his barred b is also listed as the word sign "would"; not settled.
- **Word signs of ours (14 codes): 6 agree** (and, in, to, but, I, the Queen of England V); **4 differ or are unclear** (me = our barred long s, while his barred long s is "you"; your = our reversed E, his "your" is a different sign; the = our heart-shaped sign, his "the" is an X-slashed sign; the Duke of Norfolk = our looped sign, his "Norfolk Rp"); **4 are absent from his key** (he = 5, quhilk = P, the Queen of Scots = D, Cecil = K). M and N (signature) stay unresolved.
- Word signs of his that we do not have: for, friend, have, is, my, not, our, that, will, with, would, Murray, Bishop of Ross (they do not occur or were not identified in this letter).

So the alphabet of key.tsv is an **independent re-discovery of the published key**. Fable received no key of his, and his page could not be loaded during our first pass. The nomenclator of this letter is partly new (the four absent codes, probable only) and partly in doubt (the four differing signs, which the sign sheet also left open for "me").

## How the key was obtained

1. **Transcription** (4 Dec 2026): two passes from the BL zooms, A by a Claude agent, B by an Opus agent working blind; arbitration rule hashed and timestamped before the passes (`validation/transcription/`). 23 lines, agreement 93.6 % (1,289 of 1,377 signs).
2. **A first pre-registered test failed** (v1, `validation/v1-failed/`): key learned on L01-L12 by the main agent, measured once on L13-L23 against a lexicon: M = 0.8457 against 0.85, and the controls were high (best 0.5433), so **not validated**; not measured again, thresholds not relaxed.
3. **A second pre-registration (v2) was never measured.** Before its measure the key changed (step 4), so it was archived unmeasured (`validation/v2-not-measured/`). It also froze the rule for the sign sheet.
4. **Fable pass**: a text-only package (cipher transcription with the sign sheet applied, sign table, unresolved signs, the reading so far; no clear copy, no Boyd, no provenance note) was sent to Fable 5.2 through the API on 4 Dec 2026 (3.63 USD); Fable also saw 8 thumbnails of f. 474. It returned a complete alphabet with homophones, nulls and codes, corrections to the transcription, and a full reading. These were adopted **mechanically**, with only three overruled by the blind sign sheet (L11 q07, L13 q06, L21 q02, all probable words).
5. **Third pre-registration (v3)**: frozen before the clear copy was opened (freetsa 2026-12-04 20:49:23 GMT).

## Validation (v3), measured once

- **Test** (`validation/v3/PREREG-v3.md`): the 195 words that the reading classes sure are compared with the clear copy Cotton Caligula C III f. 102r-v after normalising 16th-century spelling and Scots/English equivalences (EQUIVALENCES.tsv, a generic table not drawn from the copy). Controls: 200 permutations of the letter alphabet (seed 20261205102). **Pass if M >= 0.85 and M >= best control + 0.30.** One measurement, never redone.
- **Result** (`validation/v3/RESULTAT-VALIDATION.md`, raw `MESURE-V3-RESULTAT.json`): **M = 0.8615 (168 of 195 sure words confirmed); best control 0.0615 (mean 0.0056); pass.** The margin over the absolute threshold is small (+0.012); the gap to the controls is large (+0.80). Split L01-L12 / L13-L23 (secondary): 0.858 / 0.865.
- **The clear copy was read after the freeze** in two passes: A by the main agent (knew the reading), B blind (sealed until the freeze, sha256 459294e0...), agreement 92.8 % (389 of 419 words); 30 disagreements settled by a third targeted blind reading (ARBITRAGE-C.tsv), B prevailing when C matched neither.
- **The 27 sure words not confirmed** (RESULTAT-VALIDATION.md) are real differences between the Scots cipher and the English copy (sould/shald, force/feare, labour/favour...), a normalisation too narrow for short Scots words (ueil/well, thareeftir/therafter) and line-break misalignments. They count against the validation, never for it.
- **Contamination, declared before the measure**: the main agent knew Boyd's analysis, the incipit, the ending and the marginal date of the copy, and about ten doubtful words of pass B. None of it affected the key or the reading, which came from Fable and were adopted mechanically. Fable never received f. 102, Boyd or the provenance note.
- **Limits**: the check is on sure words only; the nomenclator stays probable; 14 % of the sure words are not confirmed; the margin on the absolute threshold is thin; the first test (v1) failed.
- **Hashes and stamps**: `PREREG-v3.sha256` (manifest sha256 4b6a714d...), freetsa 2026-12-04 20:49:23 GMT; `AVANT-MESURE.sha256` (inputs, hashed before the measure); `RESULTAT.sha256`, freetsa 21:01:23 GMT. The `.tsq`/`.tsr` files are in `validation/v3/`. Manifest paths are those of the working folder; see `validation/README.md`. `measure_v2.py`, `build_clair.py`, `extract_lecture_v3.py` are included and need only the Python standard library.

## What the clear copy shows afterwards (not applied to the frozen reading)

Made after the measure; they do not feed back into M. Details in `validation/v3/CSP-521-RAPPROCHEMENT.md` and RESULTAT-VALIDATION.md.

- D = Queen of Scots and V = Queen of England confirmed; K = Cecil; the sign N read as the Duke is "the duke of Norff"; S = me; 5 = he; l = but; the three-bar E = and.
- L15 "could lyke ueil" is "could like well": **Cecil is favourable** to Norfolk's marriage.
- L09 "{k}eipar" (read by Fable as the Lord Keeper) is **the Earl of Leicester** in the copy: Fable's guess was wrong on this point.
- The copy's marginal date reads 1571; the date is not settled (above).

## Reading (reading.md)

Sure 1,091 characters (76.8 %), probable 257 (18.1 %), restored 35 (2.5 %), unresolved 38 (2.7 %), total 1,421. These are Fable's counts, made before three replacements (all probable words) that the blind sign sheet imposed; they were not recounted. Under the 95 % rule: **read in part**. The remaining probable text is mostly the nomenclator codes. Passages that resist are listed in reading.md.

## Sign checks

A blind sheet of 20 questions on doubtful signs (4 Dec 2026). **Rule written and hashed before the answers:** `validation/v2-not-measured/PREREG-v2.md` section 1 (R1-R5) and `PLANCHE-EFFETS.tsv`, manifest `PREREG-v2.sha256` (sha256 cd7b838a...), freetsa 17:24:40 GMT. Brice Dudout picked the shape he sees for one boxed sign per question, among shapes cut from the same document plus "none", with no value or reading shown. 3 hidden known-answer controls (q08, q12, q19), **3 of 3 passed** (the key of the controls is not published: it identifies the signs). Of the 17 doubtful signs: 6 answered with a shape (q01, q05, q07, q10, q13, q18; q18 uninformative, he notes forms 1 and 2 are the same), 10 "none" (the sign stays unresolved), 1 not answered (q09, sign unchanged). Effect: 16 sign changes in the transcription; **no word was promoted**; "wryting" (q18) moved from sure to not sure, so the sure words fell from 202 to 201 in v2 and are 195 in v3 after Fable's reclassification. Three Fable values were overruled (L11 q07, L13 q06, L21 q02). The sheet's thumbnails came from BL images and are not published; his answers (verbatim): `validation/v2-not-measured/reponses-ross-0412-chat.txt`. A model wrote the rule, cut the thumbnails, built the sheet, scored it and interpreted the remark. This checks sign shapes, not the key or the reading.

## Prior work

- **Tomokiyo** (https://cryptiana.web.fc2.com/code/mary.htm, section Caligula C III, "no.224 (f.515)"): f. 474 is in the Norfolk Cipher, same key as C II ff. 66-75, "Undeciphered; partial decryption on the first line"; he points to the printed text in Froude and SP 53/5. The cipher and its key are known (above).
- **Froude, History of England from the Fall of Wolsey to the Death of Elizabeth, vol. 10, pp. 120-121**, from SP 53/5 (cited by Tomokiyo; not seen by us): the content, dated 1570.
- **CSP Scotland III (Boyd, 1903) no. 521**, pp. 386-387, "Bishop of Ross to Norfolk, Oct. 11 [1570]": analyses the letter with citations from two clear copies of the time, SP 53/5 and Calig. C III f. 102. It does not identify f. 474 as the cipher original. Planta 1802 describes f. 474 as "a cypher not decyphered". So the content was known and is not a first reading.
- Comparison of key.tsv with Tomokiyo's key: see above.
- **Not verified**: CSP Scotland III no. 520 (Calig. C II f. 76, Cecil's extracts "out of the lettres in ciphre 1570, 1571", printed in Wright) and Wright's edition may already give period decipherments of neighbouring ciphers; Murdin (1759) and the Salisbury MSS mention the Chatsworth letter carried by Goodyear's boy. Froude was not seen.
- Catalogue 933 reads "open" (28 Oct 2026); research/leads.json and DECODE: nothing for f. 474.

## Other Caligula C II pieces (no new lead)

The Calig. C II pieces ff. 66-75 are the Norfolk Cipher that Tomokiyo and the project already know: f. 74 is `targets/norfolk1570`, and ff. 66, 69 and 75 served Tomokiyo to build the key. We announce no new lead there. If the comparison above holds, the nomenclator codes of this letter (he, quhilk, D, K, probable only) might help with the nomenclator signs of norfolk1570 that are not in the key; not tested, and our values for them are probable at best.

## What is open

- Nomenclator values (14 codes) confirmed only in part by the clear copy; a fresh sample (another Ross or Mary letter in this cipher) would test them.
- Unresolved signs, line ends and the subscription (L23); the unresolved passages in reading.md.
- The date (1570 or 1571) and anteriority beyond Froude, Boyd and Tomokiyo (CSP III no. 520, Wright).
- A person's check of the key and the reading.

## Transcription doubts

Two passes from the BL zooms (A by the main agent, B blind), then Fable's corrections and a blind sign sheet (see Sign checks). Doubtful signs are marked `<a|b>` (two readings) or `‹qNN›` (left open) in transcription.txt. "checked: image" below means the shape on the BL zoom, by the two transcription passes and, for the sheet questions, by Brice Dudout's blind choice of shape; no enlargement without overlay was re-cut for this write-up (the BL images are not in the repository).
- sign "5" vs "S" (he / me) at L13 q06 and L21 q02, and the code P at L11 q07 (L13 and L21 "me", L11 "quhilk") - read: left open (q06, q02 "none of the shapes") or w (q07, by the sheet), against Fable's me / quhilk; checked: image (blind sheet, controls 3 of 3), decode (the three words were probable, no sure word changes)
- L03 `<T|H>` (q10 answered H), `<F|E>` (q15 'none') and L02 `<F|E>` (q04 'none') - read: H as answered, the two F/E signs open; checked: image (blind sheet), decode (the words stay probable or open)
- L01 `<4|H>` ("last", q05 answered 4) and L01 c vs cc ("wryting", q18) - read: 4 as answered; for q18 the two forms look the same, so "wryting" left the sure list; checked: image (blind sheet), decode
- L23, signs M ... N and the subscription (q14, q16, q20 'none') - read: unresolved; checked: image (blind sheet), decode (the clear copy gives "Rosse" as the signature, not applied to the frozen reading)
- L04 "hx" in "quhom" (signs 3 O), L09 "uhi‹ce› they ‹.. 5›ome", L10 "ni{cx}t", L12 "this ‹o.g›", L16 "nou ‹5› is not", L17 "‹ithe›" - read: left as marked, unresolved or probable (see "Passages that resist" in reading.md); checked: image (the two passes and Fable's 8 thumbnails, not asked on the sheet and not re-checked on an enlargement), decode; the sense asks for quhom, nixt or nicht and so on, no sign settled
- line breaks in the clear copy and the 30 disputed words of its two passes (ARBITRAGE-C.tsv) - read: B prevailing when the third blind reading matched neither; checked: image (the clear copy f. 102 zooms, three readings), decode; these concern the validation, not the key

## Remaining gaps

- 14 nomenclator codes classed probable (the clear copy confirms several after the measure, not applied) - blocker: no-key-material; no key of the time found, a fresh sample in the same cipher needed
- unresolved signs and groups in L03, L04, L09, L12, L16, L17, L22 and the subscription L23 - blocker: illegible; each occurs once or twice, to be re-read on the original
- the nomenclator signs of f. 474 that are absent from or differ from Tomokiyo's key (he, quhilk, D, K; me, your, the, Norfolk) - blocker: no-key-material; a fresh sample in the same cipher needed

## Escalation

- [x] siblings: the Norfolk Cipher pieces of Caligula C II ff. 66-75 are Tomokiyo's and the project's (f. 74 = targets/norfolk1570); no new lead announced. Other pieces of Caligula C III: f. 426 is the MB cipher (known), f. 471 another system, f. 410 is Lethington 1572 (Wright 1838).
- [x] clear-pages: the contemporary clear copy f. 102r-v was read in two passes after the freeze and used to validate; SP 53/5 not seen.
- [x] known-keys: Tomokiyo's Norfolk Cipher key compared by hand after the reading: 21 of 21 letters agree; word signs 6 agree, 4 differ, 4 absent from his key (comparison above); no Ross key found elsewhere (DECODE, leads.json).
- [x] print: Tomokiyo's page read afterwards; CSP Scotland III no. 521 (Boyd, 1903) read after the freeze of the reading; Froude vol. 10 pp. 120-121 cited by Tomokiyo, not seen; CSP III no. 520 and Wright not checked.
- [x] key-rebuild: key rebuilt twice (v1 by the main agent, failed validation; v3 by Fable 5.2 through the API, validated once).
- [x] retry: unresolved signs retried by the blind sign sheet; the rest needs the original.
- Open after this: a person's check of the key and the reading; the date; a fresh sample for the nomenclator.

## Files

- transcription.txt, key.tsv (CC BY 4.0), reading.md, translation.md, profile.json.
- validation/ (see validation/README.md): transcription passes and rule, the failed first test (v1), the unmeasured second pre-registration (v2) with the sign sheet's rule and answers, the third pre-registration and its one measurement (v3), the clear copy readings, the measure scripts (standard library only) and Fable's answer as received. The v1 measure script needs a lexicon that is not in the repository (its hash is in the manifest).
