# Charles XII to Gyllenstierna, 24 May 1702, and the Council of the Realm to Gyllenstierna, 14 June and 6 August 1710 (NLA Stade Rep. 5a Nr. 670, Karl1700 key)

Status: in progress. Contributed for review; not written up. The letter of 1702 is read: 166 of 173 cipher words come from the key, 7 have a letter supplied or changed (96.0%). The letter of 6 August 1710 is read in part: 354 of 430 cipher words (82.3%); probable words count as holes. The letter of 14 June 1710 is decoded, not read: 345 of 547 groups have values.

Niedersächsisches Landesarchiv, Abt. Stade, Rep. 5a Nr. 670 (old shelfmark Fach 76 Nr. 38), "Diverse chiffrierte Schreiben von und an Generalgouverneur Nils Gyllenstierna", 1700–1711. The images are the DDB/Arcinsys digitisation (aufn numbers below). Transcriptions, key, readings and translations are by Gustav Fagerlind with Claude (AI), December 2026. Contributed under CC BY 4.0.

`18r L01` means fol. 18r, line 1 of the page. Only lines that hold cipher are listed in the transcriptions.

| doc | letter | folios (aufn) | groups | cipher words | holes | read share |
|---|---|---|---|---|---|---|
| 1702 | Charles XII, Praga near Warsaw, 24 May 1702 | 18r–19v (0019–0021) | 345 | 173 | 7 | 0.960 |
| 1710aug | The Council, Stockholm, 6 Aug 1710 | 40r–42r (0041–0044) | 802 | 430 | 76 | 0.823 |
| 1710jun | The Council, Stockholm, 14 June 1710 | 44r–46r (0045–0047) | 547 | – | – | decoded, not read (345 of 547 groups have values) |

Groups are counted from the decryption files (shift signs 8 and 9 not counted). Words and holes are counted on the reading files, outside the clear ⟨…⟩, by the strict rule of README Conventions: a probable word ([?word]), an unread group and a word with a supplied letter are holes (recounted in the review of PR #3379).

## Not covered elsewhere

These three letters carry no decipherment of the time in the file. They are not part of `stade1710` (fols. 83–85, Charles XII 26 April 1710, Brice Dudout), nor of the K1710 dispatches of 6 Nov 1710 (fols. 76–80, 100–101, PR #2673, Viktor Kvant). Kvant's inventory of the file (Zenodo 10.5281/zenodo.25372158, 18 Dec 2026) lists aufn_0005–0031 as glossed and aufn_0037–0048 as plain text. Fols. 18–19 (aufn_0019–0021) and 40–46 (aufn_0041–0047) are in fact enciphered and carry no gloss. Searched 23 Dec 2026: issues, pull requests and code of this repository, the catalogue, Zenodo, web search.

**The letter of 1702 is known in clear.** Its registered clear copy is in the Riksregistraturet: Riksarkivet SE/RA/1112.1/B/629, image A0039124_00919–00921 (pp. 907–909), "Till Generalen Gyllenstierna at marchera med troupperne till Cracau". So "unread" applies to the cipher copy at Stade only, not to the content. The reading was made before this copy was found; the copy was then used to check it (below). No clear copy of the two letters of 1710 has been found: Riksregistraturet B/647, B/649 and B/650 (A0039142, A0039144, A0039145) were searched by date, and NLA Stade Rep. 5a Nr. 916 (the Council's clear letters to Gyllenstierna, 1705 to 13 Dec 1710) holds clear letters only.

**The Council's letter of 22 Nov 1710 (fols. 47–62)** in the same file uses another system. It was first broken by Viktor Kvant (Zenodo 10.5281/zenodo.25372997, 18 Dec 2026). We broke it independently on 23 Dec 2026, before seeing his deposit, and our key agrees with his on 99.3% of the groups we rate as secure. That work is not part of this contribution.

## The system and the key

A numerical nomenclator with codes in alphabetical order. A loose `8` means that three-digit groups follow, a loose `9` that four-digit groups follow; the writer switches as often as he needs. In the letter of 14 June 1710 the digits are written without separators, so the groups have to be split from the shift signs.

`key.tsv` holds 388 values with a grade:

- A (162): attested in the decipherments of the time written over the King's letters of 29 March, 13 May and 16 July 1700 in the same file (fols. 22–24, 27, 29).
- B (54): from the alphabetical order and the 1702 text.
- F (16): set or corrected after the clear copy of 1702.
- D (116): from context in the letter of 6 Aug 1710, consistent with the order.
- E (40): probable only. Words that rest on them are marked `[?word]` in the reading.

The key is not the fol. 106 key (Kvant, Zenodo 10.5281/zenodo.25371066; none of 188 shared numbers has the same value) nor K1710.

## How the 1702 letter was read, and what the clear copy corrected

The key was built from the 1700 decipherments, and the letter was read with it before the clear copy was known. Right before the clear copy: the sense and nearly every word. Wrong or unread before it: 4789 (guessed Wismar, is Bremen), 235 and 237 (huru/hwad exchanged), 234 (hwar, is hos), 2405 (lägenhet, is lust), 393 (stor), 2498 (riktig), 3402+2717 (tresk), 369 (sig, divided wrongly), 259 (read kom, is kan). These carry grade F.

## Summaries

- **1702.** Charles XII orders Gyllenstierna to march at once with the troops of Pomerania and Bremen, and with Count Mellin's infantry regiment, by the direct road to Kraków, whether or not Saxon troops are moving there; to keep discipline, provision the troops through the inhabitants under the enclosed ordinance, spare the noble manors from quartering, and tell the inhabitants that the Swedes come as friends so long as they take no part in the King of Poland's undertakings.
- **1710aug.** The Muscovite's progress in Livonia and Finland endangers the whole Realm. Denmark has put to sea with its fleet and many transports to fetch Russian troops into Sweden while its troops on Zealand attempt a landing in Scania. The Swedish fleet is not yet a match for the Danish; the army in Scania is only six or seven thousand men. The German provinces are safe while the neutrality holds. Gyllenstierna is to keep three regiments ready "in the greatest secrecy" to embark when the Swedish squadron comes off Rügen, with transports and provisions.
- **1710jun.** Money and troops for Finland and the fleet; readable pieces include "Finland, Lifland och Estland", "utrustning", "Moscov", "Kongl. Statscontoret", "flottan", "hindra Danmarck".

## Remaining gaps

- 1710aug: 44 words with an unread group or a supplied letter, mostly codes that occur once or twice, among them 1478, 3444, 4736, 3427, 387, 383, 576, 1480, 563, 4404, 473, 4415, 551, 3767, 147, 1426, 300, 6484, 437, 290, 574, 4436, 155, 2722, 4712, 282, 1794, 1767, 1418, 246, 345, 1493, 4430, 475, 195, 2403). Blocker: workable. Another letter in this key, or the Council's draft, would settle them.
- 1710aug: 28 more words rest on grade-E values (marked [?word]). Blocker: workable.
- 1710jun: 202 of 547 groups have no value, and the split after clear text is uncertain where the writer may or may not restart in four-digit mode (lines marked * in the decryption). Blocker: workable; needs the values of 1710aug fixed first and a second pass with the language model.
- No clear copy of the 1710 letters. Blocker: needs-physical-access (the Council's drafts, Riksarkivet, not online).

## Escalation

- [x] known-keys: Karl1700 (from the glosses of 1700) fits all three letters; K1710 and the fol. 106 key do not.
- [x] clear-pages: the Riksregistraturet copy of 1702 was found and used; none found for 1710 (B/647, B/649, B/650, Stade Nr. 916).
- [x] siblings: the 1700 letters with glosses built the key; the 22 Nov 1710 letter is another system.
- [ ] print: web search only; no printed edition of these letters found, which is not proof that there is none.
- [x] key-rebuild and retry: the key was extended from the 1710aug context; 1710jun was decoded with it.

## Checks

- Second reading of all digits against the images on 23 Dec 2026: 1702 agrees throughout (one doubt: 18v L12 "9 1728 8 449" could be split "9 172 8 8 449"; 1728 fits the key); 1710aug agrees, with three doubtful figures (40v L11 last group 510 or 511; 40v L13 3767 or 3769; 42r L10 "578" overwritten, perhaps 548); 1710jun: one correction (44v L21, a superfluous 8), and 45v L22 is read "4297 8 520 181 404 453" although the 8 looks like a 6, because it gives "nu förtiden".
- `python docs/_check_reading.py stade1700` scores the Swedish readings low (the 1702 reading, which the clear copy confirms, scores 0.10): the Swedish word list does not know period spellings such as troupper, wår, hafwe, inwånarne. The same holds for the Swedish reading of `stade1710` (0.2).

## Transcription doubts

See `## Checks`. No independent second transcription exists; the second reading was by the same agent, from fresh crops of the images.

## Sources

- Images: Deutsche Digitale Bibliothek / Arcinsys Niedersachsen, NLA ST Rep. 5a Nr. 670, aufn_0019–0047.
- Clear copy of 1702: Riksarkivet, Riksregistraturet, SE/RA/1112.1/B/629, A0039124_00919–00921.
- Viktor Kvant, Zenodo 10.5281/zenodo.25372158 (inventory and keys of the file) and 10.5281/zenodo.25372997 (22 Nov 1710).
- Brice Dudout, `targets/stade1710/` (K1710).
