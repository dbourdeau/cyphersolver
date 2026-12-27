# Damas 1787: the governor of the Windward Islands to the minister of the Navy, Martinique, 2 Nov 1787

Status: read (Brice Dudout, 27 Dec 2026, sure words only: 285 of 298 cipher words = 95.6%, the four clear words inside the cipher left out; 3 probable, 8 restored, 2 unresolved; bar 284; see "464 = outre and 190 = usage"). Before: read in part, 283 of 298 = 94.97% (recount of the maintainers, 22 Dec 2026). Was given as 285 of 302 = 94.4% on 3 Dec 2026, with the clear words. Was 281 sure / 286 with probables = 94.7% on 5 Nov 2026; three numbers came on 3 Dec from cipher/clear pairs of the time, see "Three values from pairs of the time".

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Not in the catalogue. Published write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#damas-1787

## Document

Archives nationales d’outre-mer (Aix-en-Provence), COL C8 B 16, no. 61 (images FRANOM23_C8B_16_0260–0261); IREL record: “Nouvelles des îles anglaises (chiffrée). 2 p.”.
2 November 1787 (no. 501, signed original). Martinique → Versailles. Sender: The comte de Damas, governor general of the Windward Islands (signed “Damas”). Recipient: The Secretary of State for the Navy.

In autumn 1787 the Dutch crisis raised fears of a new war with Britain. The governor general of the Windward Islands sends news from Dominica in clear, then switches to cipher to say what he would do if war came and what he lacks: artillery, orders, money. The letter, marked “ciphered” in the inventory, bears in the margin “Chiffre du 25 avril 1778”: Bouillé’s cipher (see Bouillé 1778), still in use nine years later.

## System and key

“Chiffre du 25 avril 1778” (margin note), i.e. Bouillé’s cipher of 1778–1782: a numerical nomenclator of about 850 numbers, syllabic, with homophones and code names (138 Dominica, 428 Guadeloupe, 752 St Lucia). Checked before reading: the 1779 key covers 92%; most frequent numbers 361, 817, 607, 250 as in Bouillé; “M. le comte de Grasse” enciphered exactly as in 1779.

Key: K6 of `targets/bouille1778` (490 values from the pencil glosses of seven letters of Bouillé, 1779-1780), frozen before validation, plus three values (208, 762, 493) from cipher/clear pairs of the time, recorded in `key.tsv` on 3 Dec 2026, 831 (22 Dec) and 190 and 464 (27 Dec 2026) (see below).

## Validation

K6 frozen, then tested on a held-out letter of the same cipher (Bouillé no. 415, ANOM C8 A 79 fol. 70, 190 groups) against its modern translation: 0.894 of words and 0.897 of characters, against at most 0.182 and 0.174 for 200 permuted control keys (criterion >= 0.85 on both, fixed in advance). Before reading Damas, the identity of the cipher was checked: the key covers 92% of the groups, the most frequent numbers are those of Bouillé (361, 817, 607, 250), and "M. le comte de Grasse" is enciphered exactly as in 1779.

## Reading

First published decipherment, to our knowledge. Count of 27 Dec 2026 under the rule of 19 Nov 2026 (README Conventions: only sure words count as read): cipher part (463 numbers; 298 cipher words, the four words *du 4 août 1786*, in clear inside the cipher, being left out by the rule of 16 Nov 2026), 285 sure (95.6%), 3 probable {x}, 8 restored from the sense [x], 2 unresolved ‹…› (‹269›, ‹686›). The bar is 284. Before (22 Dec 2026): 283 sure (94.97%); 464 = outre and 190 = usage now come from two letters of Bouillé with their clear text of the time (key.tsv). Tabago (831, twice) is now attested by two cipher/clear pairs of the time; before: 281 of 298 (94.3%; given then as 285 of 302, with the four clear words). The three numbers 208 = j'ai, 762 = tant and 493 = chacun now come from cipher/clear pairs of the time (key.tsv), so J’ai (2 words), tant and chacune are sure; before: 281 sure, 5 probable, 12 restored.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`.

## Notes

- Context. In September–October 1787 the Prussian intervention in Holland, backed by Britain, raised fears of an Anglo-French war; France backed down at the end of October. Damas does not know it yet: he plans the defence of the islands France held after 1783 (St Lucia, Tobago) and thinks of retaking Dominica, returned to Britain at the peace of 1783 after Bouillé took it in 1778. The artillery he lacks had left with de Grasse’s squadron in 1781–1782; the rest of the name (Saint‹…›) is not written: the encipherer put only the number for “saint”.
- Probable words {x}, with justification. {entièrement}: ent.788.e.ment, 788 = ièr not attested. {affûts}: af.90.s; 241 = af is glossed; 90 not attested. {attendant}: at.te.n.620, 620 = dant not attested.
- Words restored [x], with justification. [guerre]: 300 (“si la 300 avec l’741 avoit lieu”); 710 = guerre is glossed, 300 would be a homophone; the same phrase recurs below with 710 (“si la guerre survient”). [Angleterre]: 741, the only possible country in 1787 against the “isles angloises”. [d’]: 808 (“je n’ai pas reçu 808 ordres”). [lieu]: 644 (“qu’il y ait 644 à craindre”). [et] (×4): 244, always between two coordinated terms (“munitions 244 artillerie”, “sa garnison 244 celle de la Martinique”, “deux cent trente 244 celle de…”). (Tabago, 831, twice, was restored here until 22 Dec 2026; see the pairs below.)
- Unresolved. ‹269›s (“vous verrez par les 269.s que l’on prend dans cette isle”: “measures”, “dispositions”?); ‹686› (“un approvisionnement de 686 et de boulets”: powder?). (464 = outre and 190 = usage were unresolved until 27 Dec 2026.)
- Prior work. The inventory marks the piece “ciphered” without summarising the cipher; no decipherment on the images or the neighbouring leaves (store return of 1 November and Foulquier’s letter of 12 November, both in clear); nothing in Daniel Bourdeau’s repository (28 October 2026).

## Remaining gaps

- Codes 269 and 686 (2 words, each once) - blocker: no-key-material; not glossed in the K6 key nor in the pairs of the time (464 and 190 were closed on 27 Dec 2026)
- The 8 words restored from the sense (guerre 300, Angleterre 741, d' 808, lieu 644, et 244 four times) - blocker: no-key-material; the numbers are not attested in K6 nor in the pairs of the time and are forced by the syntax
- The 3 probable words ({entièrement} 788, {affûts} 90, {attendant} 620) - blocker: no-key-material; one number in each word has no attested value (90 checked on the image, 18 Nov 2026: a clear 90, not 99); 90 = fût is a proposed value from isologue evidence (issue #2507, Brice Dudout: row T10 of the same table in another cipher, grassebouille1779 code M, gives af.fu at the place of af.90.s), not counted until a clear text or gloss confirms it (round 12 review, 17 Dec 2026), so {affûts} stays probable

## Escalation

- [x] siblings: the neighbouring leaves of COL C8 B 16 (the store return of 1 November and Foulquier's letter of 12 November) are in clear; no decipherment on the images or the neighbouring leaves
- [x] clear-pages: same leaves; nothing that deciphers the cipher part
- [x] known-keys: the margin names the "Chiffre du 25 avril 1778"; K6 of targets/bouille1778 covers 92% of the groups and was validated on Bouillé no. 415 (0.894 of words)
- [x] print: web search 7 Nov 2026 for a printed or online decipherment of this letter (ANOM COL C8 B 16 no. 61, 2 Nov 1787): nothing; the only Damas hits concern 1790-91; not in DECODE (not in the catalogue)
- [x] key-rebuild: 7 Nov 2026, every key table of this cipher in the repository was searched for the 16 open numbers (bouille1778, grassebouille1779, martinique1778). 269, 686 and 190 have no value anywhere; 464 = ar gives no sense here; 493 = chacun is attested only from the sense of 'cent chacun' in the Grasse-Bouille letter, not from a gloss, so chacune stays restored; 300, 741 and 831 have values only in grassebouille1779's code M, a different cipher; 762 is itself unresolved in martinique1778 f. 19. No restored word could be raised to probable
- [x] key-rebuild, correction of 3 Dec 2026 (Brice Dudout): two points of the line above do not hold. 762 = tant and 493 = chacun are attested by cipher/clear pairs of the time in Bouillé's code B (C8 A 81 f. 212-213 and C8 A 80 f. 113-115), and 208 = j'ai by C8 A 81 f. 55-56; see "Three values from pairs of the time". J'ai, tant and chacune become sure words
- [x] retry: nothing to retry with: the cross-check above gives the unread groups no new value, so the count stayed at 286 of 302 (94.7%, certain + probable); after the correction of 3 Dec 2026 the count is 285 sure of 302 (94.4%) under the rule of 19 Nov 2026, two words short of the 95% bar

## Three values from pairs of the time (3 Dec 2026)

Brice Dudout, with Claude Opus 5.5 agents. Bouillé's letters of 1779-1782 in code B survive in some cases with a clear
copy or a decipherment of the time beside the cipher (ANOM COL C8 A). On 28 Oct 2026 four such pairs were aligned group
by group to extend K6: K7 was frozen on three of them (SHA-256 23248c6c...99aa) and validated on the fourth, held out
(C8 A 80 f. 113-115, Bouillé's memoir of 14 Sep 1781, 485 groups, cipher transcribed and frozen before its
decipherment was opened: words 0.825, characters 0.889 against at most 0.149 / 0.089 for 200 shuffled keys); K8 = K7 +
that pair (519 values, SHA-256 e0763cb1...7283). Three numbers left open in this letter have a value in those pairs:

| number | value | pair of the time | cipher and clear |
|---|---|---|---|
| 208 | j'ai | C8 A 81 f. 55-56, Bouillé no. 624, 4 Mar 1782 (clear copy f. 56) | the cipher opens 208.469... and the clear "J'ai lu toutes les lettres" |
| 762 | tant | C8 A 81 f. 212-213, Joubert, 4 Apr 1782 (clear copy f. 212) | 636.762.381.303 = "[hôpitau]x, tant des troupes" |
| 493 | chacun | C8 A 80 f. 113-115, Bouillé, 14 Sep 1781 (decipherment of the time) | 513.81.143.493.361.622.304 = "mettre sur chacun de ces vaisseaux" |

Each value rests on one use in one pair. In Damas they give "J'ai attendu les ordres" (2 words), "tant pour les
{affûts}" and "huit cents hommes chacune" (493.e; the e is a key value). The three were added to `key.tsv` with their
source, and `decryption.txt` shows them; the reading is unchanged apart from removing their marks. Nothing else was
changed: no transcription change, no other number given a value, the restored and probable words above stand. 762
remains unresolved in martinique1778 f. 19 in that target's own files; this note does not touch them.

Count, sure words only (README Conventions, 19 Nov 2026): 285 sure of 302 cipher words = 0.944 (was 281 = 0.930 sure
only); 3 probable, 10 restored, 4 unresolved. The class stays read in part: the bar needs 287. The images (ANOM IREL)
carry no licence and are not included.

## 831 = Tabago from two pairs of the time (22 Dec 2026)

Brice Dudout, with Claude agents. Two letters of 1782 in the same code survive in ANOM COL C8 A 81 with their clear
text beside them:

| cipher | clear of the time |
|---|---|
| f. 105 (image FRANOM23_C8A_081_0180, l. 2-3): `...332.482.56.45.822. / 266.831.` | f. 106-107 (images 0183-0184): "alors il n'y aura plus a craindre que pour S.t Vincent / et Tabago." |
| f. 97 ff. (image 0168): `369.397.817.417.786.266.831.45.439. / 719.607.817...` | f. 99 v. (image 0171), headed "déchiffrement" on f. 99: "S.t Eustache et tabago pour sauver les autres" |

The neighbours are values the key already had: 56 que, 45 pour, 822 Saint-Vincent, 266 et; 369 saint, 397 eu, 817 s,
417 ta, 786 che, 719 ver. (439 has the value nu in the key; here the clear wants *sau*, which is left open.) So 831 = Tabago stands on two independent uses, not on the sense of Damas's letter.

How it was read: rule and counting written and hashed first (SHA-256 370d10e5...a96d13, local, not timestamped outside).
Two fresh Claude Sonnet readers, each blind to the other, to the key and to the question, transcribed the crops: one the
numbers, one the French. The first read 831 in both pairs and at both places in Damas (images FRANOM23_C8B_16_0261,
l. 10 and l. 17 of the page's cipher); all 51 of its groups on Damas's leaves agree with `transcription.txt`. The second read
"Tabago" at both aligned places. Model readings, not a person's.

Count: two words more. The total of 302 included the four words *du 4 août 1786*, which are in clear inside the cipher; only cipher words count (README Conventions, 16 Nov 2026). So 281 -> **283 of 298 = 94.97%**, one word short of the bar (284). Contributor's figure: 287 of 302 = 95.03%.

Not counted, for a later check:
- *{entièrement}* (226.788.17.245): the first pair of f. 97 has `226.788.361.380` = "entiers de terre", so 788 is *iers*
  there, a plural. A use for *-ier-* without s is still wanted; the word stays probable.
- 269 (*précautions*), 741 (*Angleterre*) and 808 (*vos*, which would make it "vos ordres", not "[d']ordres"): each is
  attested once, by a modern transcription or translation filed with the letters (C8 A 81 f. 114; C8 B 15 no. 61 bis), read
  by one model reader that knew the question. They stay as they were.

The images (ANOM IREL) carry no licence and are not included.

### Integration check (3 Dec 2026, maintainer review round 5, PR #1211)

`key.tsv`, `decryption.txt` and `reading.md` agree on the three values, and the marks of the cipher part give 3
probable and 10 restored words, consistent with 285 sure / 3 / 10 / 4 of 302. The three values fit their sentences
and agree with the context values 208 = j'ai and 762 = tant already used in `targets/martinique1778` (NOTES there).
Not in this repository: the three pairs (ANOM C8 A 81 f. 55-56 and f. 212-213, C8 A 80 f. 113-115) as transcribed
and aligned, and the K7/K8 key files with their hashes (23248c6c..., e0763cb1...); the three values rest on the
contributor's record until those extracts are committed. Not checked on the ANOM images. Two sure words short of the
bar; still read in part.

## 269 = précaution, from a modern transcription only (24 Dec 2026, not counted)

Brice Dudout, with Claude agents. The proposal of 22 Dec 2026 was read again by fresh readers. In ANOM COL C8 A 81 f. 114
ff., image 0199 has `87.211.185.607.817.269.817.45.607.580.705.398`, and a **modern** handwritten slip filed with the letter
(image 0200; author and date not known) has "ainsi toutes les précautions pour la sureté". No clear text of the time is known for this
passage.

Three fresh Claude Sonnet agents, one pass each, under a rule hashed first (SHA-256 dbb5a331...f1f61b0, local, not
timestamped outside): the first read 269 in that letter and in Damas's (image FRANOM23_C8B_16_0260, end of the third line of
cipher), and agrees with `transcription.txt` on the 46 other groups of the three lines; the second read "précautions" on the
slip; the third, with 269 masked, gave "précaution" as certain. Damas would then write "vous verrez par les précautions que l'on
prend dans cette isle"; he uses the word in the clear opening of the same letter. That is a fit of sense, not a proof.

The count does not change: **283 of 298 = 94.97%**, read in part, and ‹269› stays open in `reading.md`. If the maintainer accepts
a modern transcription as evidence for this number: 284 of 298 = 95.3%, the smallest number that reaches 95%, with no
margin. The same decision settles six words of grassebouille1779 (NOTES there, 24 Dec 2026).

The images (ANOM IREL) carry no licence and are not included.

## 464 = outre and 190 = usage, from clear text of the time (27 Dec 2026)

Brice Dudout, with a Claude Opus 5.6 agent. Letters of Bouillé in the same code (ANOM COL C8 A 78-81) that had not been used for
the key were searched for the numbers still open here. Two numbers are answered, each with a clear text of the time beside
the cipher:

| number | value | letter | cipher and clear |
|---|---|---|---|
| 464 | outre | C8 A 78 f. 113 (image FRANOM23_C8A_078_0181), Bouillé no. 353, 12 Sep 1779, with a decipherment in ink between the lines, in a hand of the time | `412.19..117.23.464.196.361.116.587.381` = "[du lieu.] il y a en outre beaucoup de malades" |
| 190 | usage | C8 A 81 f. 12 v. (image FRANOM23_C8A_081_0019), Bouillé and Peynier no. 117, 20 Mar 1782, with its clear copy, f. 11 (image 0017) | `488.361.38.289.705.59.256.666.718.23.840.190.762.503.250.648.718.292` = "nous devons répugner à en faire usage, tant par l'augmentation" |

Every other number of both lines already had its value in the key (23 en, 196 beaucoup; 840 faire, 762 tant), so *outre* and
*usage* are the only words left for 464 and 190. Damas then writes "il faut en outre un approvisionnement de ‹686› et de boulets
à l'usage de la marine". The second line is also a second use of 762 = tant.

**464 = ar was a slip in the key.** It rested on one group of C8 A 78 f. 31 (image 0047, "nos magasins et ar-senaux"). Looked at
again, that group is 404, the usual number for *ar* (21 glosses in K6); `targets/martinique1778/pairs1779_f3_f31_more.txt` already
reads it `404=ar?`. The same row stands in the key files of bouille1778 and grassebouille1779; 464 does not occur in their
texts, so no reading changes there and they are not touched here.

How it was read: the rule for accepting a value was written and hashed before these letters were opened (SHA-256
49a4ab0b5e6f29c126bede2c5cadb65cb722e5b9eb2d13863d7734a247585fd8, local, not timestamped outside): same code, clear text of the time, the number
sharp on the image, known values on both sides, and the value must spell the word in Damas with nothing added. One model
reader, who knew which numbers were wanted; no blind second reader and no person has checked these places. Each value rests
on one use. The numbers 464 and 190 were also looked at again in Damas's letter (image FRANOM23_C8B_16_0261): both are sharp.

Looked through for the other open numbers, without result: C8 A 78 f. 12, f. 19-20, f. 112-113; C8 A 79 f. 19, f. 25; C8 A 80
f. 43; C8 A 81 f. 12. None has 244, 269, 300, 620, 644, 686, 741, 788, 808 or 90.

Count: 283 -> **285 of 298 = 95.6%** (bar 284); 3 probable, 8 restored, 2 unresolved (269, 686). *précautions* (269, a modern
slip only) is still not counted. With only one of the two values accepted the count is 284 of 298 = 95.3%, still at the bar. The
`reading_review` in `profile.json` is of 3 Dec 2026 and is left as it is.

The images (ANOM IREL) carry no licence and are not included.
