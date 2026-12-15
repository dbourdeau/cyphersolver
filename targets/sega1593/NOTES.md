# Cardinal Sega's legation, Paris 1593: BnF fr. 3984 nos. 6 and 8 (catalogue no. 20)

Status: no. 8 read (15 Dec 2026, `texts/`, section at the end); no. 6 still open here

Split 20 Oct 2026 from the old `targets/sega1593/`, whose work (17 Sept 2026) was on the Baudouin-Desportes letters
ff. 186 and 189. That folder is now `targets/desportes1593/`; those letters were deciphered by Paolo Rosson
(1 Oct 2026) and are written up there. The Mauclerc letters, the third group of catalogue 20, are in
`targets/mauclerc1593/`. This folder keeps the two Sega items, which are in other ciphers and still open.

Nothing below has been checked here yet. It is what Brice Dudout's email of 19 Oct 2026 and his page report.

## The items (BnF fr. 3984, Gallica btv1b9060633d)

- **no. 8, f. 22r-v, Paris, 15 May 1593.** A homophonic substitution with a small nomenclator: Z separates words,
  and D, N and X are nulls. It reports on the Suresnes conference.
- **no. 6, ff. 12-17, the Curia's instruction to Sega (duplicate of 14 May 1593), c. 14,500 figures.** A different
  cipher: the figures 3 and 8 are nulls, letters are pairs of figures, and nomenclator numbers are framed by nulls
  (426 Navarra, 017 Infanta). It argues against a new excommunication and against the Infanta's claim under the Salic
  law, and it fears a "finta conversione".

## Outside work

- **Brice Dudout** (contributors.json `dudout`): candidate readings, still partial, at
  https://bdudout.github.io/europe-chiffree/en/sega-1593.html (CC BY 4.0). His second review of 20 Oct puts the
  reading breaks under 0.5 % of figures.
- **Prior work:** Tomokiyo, "Identifying Italian ciphers from continuous-figure ciphertexts (1593)", *Cryptologia*
  43(1), 2019, 23-46, doi:10.1080/01611194.2018.1503207. It gives the segmentation and a preliminary decipherment of
  three 1593 continuous-figure texts, probably including no. 6. Neither Brice nor this project has read it yet.
- **Update, Brice's email of 23 Oct 2026:** Tomokiyo 2019 had already segmented and given a preliminary reading of
  **both** no. 6 and no. 8. Brice now says so on his page and corrected his reading after Tomokiyo's; he claims as
  his own only the values of several nomenclator numbers. So the write-up credits Tomokiyo 2019 as the prior
  solution (outcome method "read from existing decipherment" unless our check adds values), with Brice's nomenclator
  values as a contribution. Not yet checked here.

## Next

1. Get Tomokiyo 2019 (cryptiana may carry a summary; the article is behind Taylor & Francis) and compare it with
   Brice's no. 6 reading: what was already deciphered, what Brice adds.
2. Check Brice's no. 8 key on the Gallica images of f. 22r-v.
3. Then write up as a contributed result (provenance contributed or mixed), credit `dudout` with role "solution",
   and Tomokiyo as prior solution if his 2019 decipherment covers it.

## Brice Dudout: comparison with Tomokiyo 2019 (credit added 4 Nov 2026)

This is the comparison that Next step 1 asks for. Brice Dudout received Tomokiyo 2019 from the author on 22 Oct 2026.
He aligned his no. 6 reading line by line on the reading in Tomokiyo's appendix, using the manuscript lines.
- His render v14 (22 Oct 2026) was made before he saw the article. It agrees with Tomokiyo's letter on 0.975 of the aligned places.
- Most differences came from his transcription, not the key. He took 27 corrections from Tomokiyo (23 cases of 0 for 6, 4 of 6 for 0) and two values from Tomokiyo's Table 1.3 (97 = s, 61 = b). Three of Tomokiyo's queried values (05, 64, 69) were not taken, because the alignment contradicts them. The result, render v16 (23 Oct 2026, published on his page), agrees on 0.981.
- No. 8: the consonant table is the same as Tomokiyo's. The vowels are the same except 71 (Brice o, Tomokiyo u).
- Priority: Tomokiyo 2019 has the segmentation, the alphabet and the first reading of both items. Brice's own additions are nomenclator values that Tomokiyo leaves as numbers (426 Navarra, 017/617 Infanta, 002 S.S., 007 Spagna, among others) and a translation.

Credited `dudout`, role "verification". Not re-checked here. The article itself is not copied, since it is a paywalled publication.

## no. 8 read and checked on the image (William L. L. Williams V, 15 Dec 2026)

Next step 2 asked for a check of no. 8 on the Gallica images. Done with Google Gemini and Claude.

- **What no. 8 looks like.** Gallica views f42 (f. 22r, 29 lines) and f43 (f. 22v, 5 lines) carry continuous figures
  only. There are no Latin letters, so the description above (Z separator; D, N, X nulls) does not fit this item. Nulls
  are a dotted 0 and a crossed 2, 6 or 9.
- **Transcription.** `texts/no8_transcription.txt`, 1,646 pairs and nulls, by Google Gemini from the 2000 px images.
  Claude checked L01 figure by figure on the full-size image (no difference). Ten groups (eight nomenclator groups and two
  letter pairs, L01-L24) were put to William L. L. Williams V as a forced-choice sheet with the answer key stored and
  hashed first (`williams_blindcheck_20261215/`): 10/10. His one doubt: L06 group 16 (non) looks close to 26; 26 is
  not in the key, and 16 gives « di non volere ».
- **Key.** `texts/no8_key.md`: letters as row-column pairs with homophones for the vowels, four nulls, twelve
  nomenclator groups. Recovered from the ciphertext; it matches what Brice Dudout reports of Tomokiyo 2019 for no. 8
  (same consonants; 71 = o here, u in Tomokiyo). Tomokiyo 2019 keeps priority for the alphabet and the first reading.
- **Reading.** `texts/no8_reading.md` and `texts/no8_en.md`. Sega reports the Suresnes conference: the League deputies
  will not hear of Navarre; Paris, « poco meno che a fato disarmati », extends the truce ten days so as not to be
  starved; rumour that Navarre will « simularsi catolico »; the Spanish ministers negotiate with the princes and
  deputies « sempre casa mia et a la mia presenza ». Strict count (v10_relabel.measure): 344 words, 13 holes = 0.964.
  Holes: groups 45, 30, 33 and the closing 12 06, which the key does not give, and the context-only values Navarra (75),
  S.S. (34), quanto (25) and a framed 32 (read as Re Cattolico), all left as `[?...]`.
- **Not done.** No. 6 is not transcribed here. Gemini's check of no. 6 f. 12r against Brice's reading is in the relay
  bundle and is not applied.


## Remaining gaps

- no. 8: groups 45 (L02), 30 (L06), 33 (L23) and the closing 12 06, which the key does not give - blocker: open-codes; values would come from a sibling letter of the same cipher or from Tomokiyo's table (not seen here)
- no. 8: the context-only values 75 (Navarra), 34 (S.S.), 25 (quanto) and the framed 32 (Re Cattolico), left as `[?...]` - blocker: open-codes; Tomokiyo 2019's appendix (print) is the check, paywalled and not seen here
- no. 8: one value differs from Tomokiyo as reported by Brice Dudout, 71 = o here, u there - blocker: open-codes; settled only with his table
- no. 6 (f. 12r) is not transcribed here; Brice Dudout's reading after Tomokiyo 2019 is credited, not re-checked, and Gemini's check of f. 12r in the relay bundle is not applied - blocker: workable; transcribe f. 12r from Gallica and decode with the no. 8 key

## Escalation

- [x] siblings: no. 6 and no. 8 of BnF fr. 3984 are the two items of this cipher; the neighbouring leaves were not paged for more
- [n/a] clear-pages: no clear or postscript page accompanies no. 8 on f. 22r-v (continuous figures only)
- [x] known-keys: Tomokiyo 2019's key as reported by Brice Dudout (the consonant table is the same; 71 differs) was compared; the table itself was not seen here
- [x] print: Tomokiyo 2019 (Cryptologia 43(1)) was compared by Brice Dudout on 4 Nov 2026 (section above); the article and its appendix were not seen here, so 75, 34, 25 and 32 stay open
- [x] key-rebuild: the key of no. 8 was recovered from the transcription (`texts/no8_key.md`), four nulls and twelve nomenclator groups, and checked on the image and by decryption
- [x] retry: the unread groups were retried against the context; 45, 30, 33 and 12 06 give no word, 75, 34, 25 and 32 are kept as `[?...]`
