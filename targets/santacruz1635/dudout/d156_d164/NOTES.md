# Santa Cruz 1635: D.156 and D.164 (catalogue 5440, 5444), read in part with the 1635 period sheet

Status: read in part (mechanical sure-word share about 85%, below the 95% bar). Nothing here replaces the readings already in `targets/santacruz1635/vandergalien/`.

Credit: the period sheet (AHNOB SANTA CRUZ C.53 D.1, PARES 12742720 fr.129) was transcribed and published by Craig Vander Galien (@CraigVG, PR #1669, `key1635/`); the rule that separates the descending hook + vowel (Ze/Za/Zo = be/ba/bo), the small looped `le` (= pe) and `L c` (= no) from `R` alone (= n) is his too. We only projected the sheet onto our sign labels (table learned on D.179 alone) and applied his rule.

Prior art checked 10 Dec 2026: D.143 and D.145 are in the 1634 key (targets/santacruz1634); D.157, 159, 161, 170, 215 are in vandergalien/; D.194 is in d194/. Issues for 5440 (D.156) and 5444 (D.164) had no deposit and no open PR.

Transcription: two independent blind passes per letter from PARES 12878189 (D.156 frames 3-6, address frame 7; D.164 frames 24-29, address frame 30), by Claude Opus agents; no image is republished. Passes agree on 95.9% (D.156) and 97.1% (D.164) of tokens (difflib ratio). Both letters decode as Spanish with the unchanged H1 reading (g = e); the H2 rule g -> P (derived on D.208) was NOT applied since it breaks the text here.

Measure (pre-registered, sha256 + RFC 3161, tools/PREREG-C14.md): sheet + split rule on D.202 (clear copy D.203, 137 words): 0.672 words / 0.880 characters; best of 200 permuted-value controls 0.453 / 0.819. The bar (0.85 and best control + 0.30) was NOT met. It checks transcription and projection only, since the key is contemporary. D.156 and D.164 have no known clear copy, so no measure applies to them.

Reading: words are cut by a dynamic-programming segmentation over a small Spanish lexicon (2,098 forms from published clear texts), then compared between the two passes. Sure = in the lexicon and identical in both passes; {a|b} = the passes differ; (angle quotes) = chunk outside the lexicon, often real Spanish that the small lexicon lacks. Counts: D.156 540 sure / 30 differing / 64 outside lexicon (85.2%); D.164 427 / 29 / 52 (84.1%).
Content: D.156 (11 Jul 1635): the defence of Milan is the king's main care; France, tied down in Flanders, holds the Valtelline; Santa Cruz and Villafranca are to disrupt France with the galleys, wintering in Spain, ready by 1 April. D.164 (14 Aug 1635): Milan and the French leagues; Marquis of los Balbases at Cremona; Cardinal Albornoz and Count Cerbelloni; the galleys to return to Naples and winter in their kingdoms.
