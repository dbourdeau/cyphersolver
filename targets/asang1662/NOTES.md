# Sanguszko archive 1662: anonymous enciphered letter, 31 July 1662 (catalogue 443)

Status: read (25 Dec 2026: sure words only 68 of 71, 95.8%, with Gdańska counted as one word, after one independent human reader judged V2 group 11 a variant of the ordinary O; 18 Nov 2026: 67 of 71, 94.4%). Was read (Brice Dudout, 29 Oct 2026; 71 of 71 words read in their sense, 67 certain, 3 probable, 1 restored, 0 unresolved; Daniel Bourdeau's 95% rule).

Contributed by Brice Dudout (Europe chiffrée), 29 Oct 2026. Published write-up (local, to be pushed when the GitHub account is restored):
https://bdudout.github.io/europe-chiffree/en/documents.html#asang-1662

## Document

Kraków, Archiwum Narodowe, Archiwum Sanguszków, teka 134/8; 2 pages; DECODE R7513
31 July 1662 (“Ultima Julij A° 1662”, in clear at the head). not stated; the writer is in a region “towards the sea” where the Elector of Brandenburg is expected (Prussia?).
Sender: unknown (a few clear words at the end: “… MM Pan”, a form of address). Recipient: unknown (a lord, “MM Pan”).
Images: DECODE R7513 (https://de-crypt.org/decrypt-web/RecordsView/7513), reproduction from the Archiwum Narodowe w Krakowie; not included.

An unsigned Polish letter, dated in clear on the last day of July 1662, enciphered throughout with 23 composite sign groups. No contemporary decipherment, no key. We broke it from the ciphertext alone, checked it on the held-out reverse, and read it in full.

## System and key

Simple substitution: each letter is written as a composite group of three or four strokes (digits, letters, squares, triangles: ☐78O = t, 15☐c = e, 50lF = i, 83yΔ = o…); 23 groups, no word division, punctuation kept; a cross over a marks ą.

`key.tsv` = key K443; `signs.md` = the 23 group shapes and their code letters used in `transcription.txt`.

## Validation

Method. Atlas of the 23 groups frozen before any computation; protocol written and hashed before computation; front (21 lines, 254 groups) for learning, reverse (6 lines, 66 groups) held out and never decoded before the key was frozen. Broken by simulated annealing on a Polish letter model (Latin, French, German and Italian score clearly lower); the Polish reads at once; two values corrected from the reading of the front only (g and k).

Validation. One measurement on the reverse: 97% of groups have a value; 86% of letters fall in words of the Polish lexicon (segmentation fixed in advance), against at most 58% for 200 permuted keys and at most 70% for 200 shuffled texts. The held-out reverse is short (66 groups): we say so.

## Reading

First published decipherment, to our knowledge. 320 groups, 71 words. Published under Daniel Bourdeau’s rule: 95% of words read as sense, counted on the enciphered part only. Here: 71 of 71 words read as sense (100%): 68 certain (95.8%), 2 probable (2.8%), 1 restored from the sense (1.4%), 0 unresolved. Sure words only: 68 of 71 = 95.8% (kozdem became certain on 25 Dec 2026, one independent human reader, see NOTES). Reasons in the notes.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`, `signs.md`.

## Notes

- The moment. In 1662 Sweden held Riga and Livonia under the Peace of Oliva (1660). The writer reads the public prayers and fasts ordered in Sweden as the herald of a war. The Crown army was then in the south-east, around Lwów, where the confederation of unpaid soldiers (1661–1663) occupied the country: hence the advice not to strip “the side towards the sea” (Royal Prussia, Gdańsk). “Kurfirst” is the Elector of Brandenburg, Frederick William, duke in Prussia; he came to Königsberg in the autumn of 1662 to bring the Prussian estates to heel. Where the writer was is not stated: Prussia is a hypothesis.
- “Do not believe every spirit.” First Epistle of John 4:1, “nie każdemu duchowi wierzcie” in the Wujek Bible (1599): a warning against false rumours.
- Probable words and the restored word. {kogs}: letters certain; we take it as “kogoś” (someone), written short; a proper name is not excluded. kozdem and Cur{f}irst: on the reverse, two groups occur only once and were not in the key drawn from the front: Ꝑt33, a variant of ϕt33 (u) (judged so by one independent human reader on 25 Dec 2026, kozdem is now certain), and Mig4, f from the sense (Curfirst = Kurfürst). zapowiedzie[i]li: one group is partly covered by an ink blot; place and sense give i.
- Punctuation. Stops and commas are the cipher’s own; “Gd. anska” is written with a stop in the middle (“do Gdańska”). The filed count treats the two separated units individually. Counting the name as one word gives 66/70 (94.3%). Between “Sam” and “zdrowie” the writer left a few words in clear (“… MM Pan”), not transcribed in full here (uncertain reading) and not counted.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

The reading already counts the enciphered part only: 71 cipher words, 67 certain, 3 probable ({kogs}, kozdem{u},
Cur{f}irst), 1 restored (zapowiedzie[i]li). Sure words only: **67 of 71 = 94.4%**, just under the bar: class
**read -> read in part**. The old 100% counted the probable and restored words as read. Not recounted word by word
here (the reading's own figures are used); no image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## Human sign check of three groups (issue #2560, 16 Dec 2026)

Brice Dudout answered a shape sheet prepared by Claude agents: form descriptions only, no values or reading shown,
three controls of known value (V6 group 5, V3 group 3, L04 group 9), all answered correctly. He is not independent:
he knows this reading. Three target questions (fewer than 8), so this is recorded here and as a solution step, not as
a `sign_check`.

- V2 group 11 (kozdem{u}): he chose the ordinary small-ring rho (the O group, = u) over the large-loop P of `O2`.
  But he does not see `t33` after it; he sees "a cross topped by a large circle", so neither offered description
  fits the whole group. If the call is accepted the word is sure and the share is 68/71 = 0.958, which would move
  the class to read on this one word. **Not applied (review of 17 Dec 2026)**: the reader's own reserve leaves the
  group's second half undescribed, and a class change should not rest on one non-independent call. The share stays
  67/71 = 0.944. A reader who has not seen the reading should look at V2 group 11 first.
  Follow-up (issue #2625, 17 Dec 2026): three AI model readings, run blind to the reading and to the human answer
  (brief hashed beforehand, controls 3/3), chose the large-loop P (option 2) with medium confidence; every reader,
  the human one included, describes the same sign, a cross topped by a large open loop, so the split is over which
  option label fits, not over what is on the page. Brice Dudout later wrote that the human reader declares not having
  known the reading (the "knows our reading" wording was a form default); the declaration cannot be checked. Not
  applied: kozdem{u} stays probable and the share stays 67/71 = 0.944.
- V4 group 4 (Cur{f}irst): he confirms the group is the one not seen elsewhere; its value f is still taken from the
  word, so the word stays probable.
- Crosses over D groups (ą): L12 groups 6 and 8 no cross, as transcribed; L05 group 2 and L12 group 11 he saw a
  cross on the last sign of the group, not over the group ("other form"); no word depends on it.
- Unit count: the contributor's tokenisation gives 72 units against the filed 71 (67/72 = 0.931); not changed here.

## Human comparison of V2 group 11 against the ordinary O (planche O2, 18 Dec 2026)

Fact observed. Rule written and hashed before the sheet was built (SHA-256 ac8861c8...99ea), answer key kept outside the sheet. Six questions, each a choice among clickable sign images, two witnesses of known answer (T1, T2). The reader, Brice Dudout, declared that he had not seen the expected reading. Both witnesses answered correctly. For the three target questions he chose the ordinary O (V4 group 2) for Q1 and Q3, and the V2 group 13 sign for Q2; he remarked that two of the options are the same sign. By the rule fixed beforehand, the sign of V2 group 11 (O2) is judged by one human reader (Brice Dudout), expected reading not seen, witnesses correct, to be a variant of the ordinary O; the 10x AI re-read of 18 Dec had disagreed. The DECODE images are not republished and stay in a private folder.

Effect. Not applied: same reader as #2560. On this answer alone the count stays 67 of 71 = 0.944 (it would have been 68 of 71 = 0.958; see the section of 25 December below); with probable and restored words counted as read the share was and stays 71 of 71. Remaining holes: {kogs}, Cur{f}irst (probable), zapowiedzie[i]li (restored).

Limits (analysis, not fact). One human reader only, not an independent second reader; a rule checked on 6 questions (3 targets), fewer than 8, so this is not a `sign_check`. The class is not changed here: the other conditions (a gap not yet tried, a second reader, the reviewer's decision) are left to the maintainer; the audit (docs/_check_writeup.py, section F) will list the target as meeting the bar.

## Sibling, key and print checks (17 Dec 2026)

Done by Claude (AI agent) for the write-up check; images fetched from DECODE with the project's cookie into a
scratch folder (not in the repository).

- **Siblings.** DECODE R7520, R7521, R7522 (ASang teka 282/2, catalogue 442: cipher slips of 5, 12 and 20 August
  1662, to Jerzy Sebastian Lubomirski per the catalogue) are written in the **same 23 composite groups**, and K443
  reads them: R7522 l. 1-3 `R J A J F J E H | E L F B, I L S D | H J C A G C O D A O P .` gives "gotowosc szwe-dzka
  continuatur." ; R7520 l. 5 "ze szwecii posla", l. 6-7 "nik od grafa Mag-[nusa] ... a Franc-". No reading of the
  slips is made here (they are catalogue 442's work; they need a transcription). The neighbouring records R7512 and R7514
  (R7514 = catalogue 447, 1763) were opened at their first page: clear letters in other hands; their cipher parts
  were not compared.
- **Group W = f (Mig4) in the slips.** On R7520 the group M i g + barred 4, the same shape as V4 group 4 of R7513
  (compared on the full-size images), stands in "grafa" (l. 6, `R P D W D`) and "a Franc-" (l. 7, `D W P D C H`),
  where only f fits. This is evidence from outside the letter for the f of Cur{f}irst. **Not applied to the count**:
  it is one agent's look at the sibling image, not a reader's check; applied, the word would be sure and the share
  68/71 = 0.958 (over the read bar), so the class change is left to the maintainer after a reader confirms R7520
  l. 6-7. The share stays 67/71 = 0.944.
- **Group O2 (large-loop u).** The slips write the u group `ϕt33` often, with rings of varying size; no instance
  was found that is certainly the large-loop form of V2 group 11, so kozdem{u} stays probable.
- **Known keys.** The Sanguszko key records on DECODE were opened: R7515 (ASang 163/19) is an 18th-century
  numerical homophonic table with a nomenclator (Stanisław, Konfederacya, Berlin, Drezno); R7460 and R7461
  (ASang 85/3) are one-sign-per-letter alphabets. None uses composite groups; none fits. The other Polish 1662 keys
  in the repository (wasowicz1662, R7501: number groups) are a different system.
- **Print.** Web searches (Polish, 17 Dec 2026) for the archive unit, the phrases "gotowość szwedzka" and "nie
  każdemu duchowi wierz" with 1662 and Lubomirski: no edition. Lasry's GL.htm and Tomokiyo's unsolved page (local
  copies) have no Polish or Sanguszko item. The DECODE records carry no decryption.
- **Retry.** The blot of front l. 7: DECODE has one image of each side only, no better image. {kogs}: the slips
  are not transcribed, so no second spelling of the word was sought.

## Transcription doubts

Checked 17 Dec 2026 by Claude (AI agent) on the full-size DECODE images (no overlay), against the decode; the only
other transcription is Brice Dudout's own atlas and his shape-sheet answers (issue #2560), not independent of it.

- the group under the ink blot (front l. 7, group 6, `?`, the i of zapowiedzie[i]li) - read: G (50lF, i); checked: image, decode; the start of the group is under the blot but its end "lF" is visible, and only the G group ends so; not applied to the count (one agent's look; applied, the word would be sure), stays restored [i].
- O2, the large-loop u (reverse l. 2, group 11, kozdem) - read: u; checked: image, decode, transcription, and on 25 Dec 2026 a blind comparison with the ordinary O by an independent human reader (see the sections below): judged a variant of the ordinary O; now certain. The 10x AI re-read of 18 Dec had disagreed (readers A and B told g11 from g13).
- W, Mig4 (reverse l. 4, group 4, Cur{f}irst) - read: f; checked: image, decode, transcription (sibling R7520, where the same shape stands in "grafa" and "a Franc-"); value attested outside the letter, not applied until a reader checks it.
- crosses over D groups (front l. 5 group 2, l. 12 groups 6, 8, 11) - read: as transcribed; checked: image (Dudout's shape sheet), decode; no word depends on them.

## Remaining gaps

- The value of the rare group in kozdem (O2, once, reverse l. 2) - blocker: open-codes; judged the ordinary O by one independent human reader on 25 Dec 2026 (word counted as sure); no certain second instance in the sibling slips.
- Cur{f}irst - blocker: open-codes; group W = f now attested in the sibling R7520 ("grafa", "a Franc-"), not yet applied until a reader checks it.
- The reading of {kogs} - blocker: open-codes; letters certain, sense taken as "kogoś".
- The blot in zapowiedzie[i]li - blocker: illegible; only one image of the side on DECODE.

## Escalation

- [x] siblings: DECODE R7520-R7522 (catalogue 442) use the same groups and K443 reads them; W = f attested there; no certain large-loop u; neighbours R7512 and R7514 opened (first pages in clear, other hands).
- [x] clear-pages: no page marked clear or postscript on R7513 or R7520-R7522; the only clear text is the dates and the "... MM Pan" of the front.
- [x] known-keys: Sanguszko key records R7515, R7460, R7461 opened, none uses composite groups; wasowicz1662 (R7501) is a number code.
- [x] print: no edition found (web search in Polish, GL.htm, Tomokiyo, DECODE records).
- [x] key-rebuild: key recovered on the front and tested on the held-out reverse.
- [x] retry: rare groups sought in the sibling slips (W = f found, O2 not); the blot has no better image; a shape sheet of 16 Dec 2026
  (issue #2560, one reader who knows the reading) left kozdem{u} undecided; the same sheet of 18 Dec 2026 was answered on 25 Dec by an independent human reader, and the word is counted on that answer (below).

## The same sheet answered by an independent reader (25 December 2026)

Fact observed. The six-question sheet of 18 December (same images, same order, same hashed rule, SHA-256 ac8861c8...99ea) was answered by a second person, recruited by Brice Dudout, who took no part in the reading and declared not having seen it. Both witnesses of known answer were correct. On the three target questions this reader chose the ordinary O (V4 group 2 twice, V2 group 13 once) and noted, on the question offering both, that the two ordinary forms are the same.

Effect. This meets criterion 3 of the rule: kozdem{u} -> kozdem. Sure words 68 of 71 = 0.958. The 18 December answer by Brice Dudout, described above, is **not applied: same reader as #2560**; the change rests on the 25 December answer alone.

Limits. One independent human reader. The rule was written naming Brice Dudout as the single reader; its criteria are unchanged. The AI readings of #2625 and of 18 December had chosen the large-loop sign. Images of DECODE R7513 are not republished. The class of the decipherment is for the maintainer.
