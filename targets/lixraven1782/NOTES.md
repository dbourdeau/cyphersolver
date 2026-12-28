# Jan LixRaven, Curaçao, to the Ten of the Dutch West India Company, 25 May 1782: a cipher alphabet taken from the governor's own instruction

Status: read. The key gives 209 of the 214 cipher words (97.7%) letter for letter with every sign sure; the sense of the other five is plain. The key was found from the
cipher alone. The writer's own description of the cipher, in a letter of six months earlier, was found afterwards. It names the passage the alphabet comes from,
and that passage gives the same alphabet, 23 letters of 23.

**The letter.** Jan LixRaven (he signs *J: LixRaaven*) governed Curaçao for the Company as lieutenant-director from 1781 to September 1782. The letter is in Nationaal Archief, The Hague,
1.05.01.02 (Second West India Company), inv. 612, scans 113 (right page), 115, 116 and 117. The cipher fills the end of the first page and the
beginning of the second (scan 114 is a second photograph of the first); the rest is in clear.

**What the enciphered part says.** On 16 April 1782 seven heavy ships had been reported, thought to be English. The alarm was fired, and LixRaven saw how few came: at most 200 burghers and
130 free negroes and mulattoes, where, with a third at sea, some 400 and 500 should have been under arms. The rest hid. A proclamation has been issued, but he expects nothing of it: the best men are
away looking for a living, because the island has no trade. Europe, he writes, probably thinks quite otherwise of the state of the island; without strong help there is no defence, and once the merchant
ships leave there are no men for the guns.

## The key

One sign for one letter, word division and punctuation kept. The plain letters stand in the order of the alphabet, without j, q and x:

    plain   a b c d e f g h i k l m n o p r s t u v w y z
    cipher  t y d e v a n r l s o g u i w p z h m c k b f        (y = ij; j = a small drawn triangle)

**Where the alphabet comes from.** On 13 November 1781 LixRaven wrote to the Ten (inv. 611 scan 501, read on the image) that Governor Rodier had a few days before handed him a letter of 1 January 1781 from
Mr. Nicolaas Willem Roell, the Company's advocate, "contineerende eenige Cijffers" for secret matters. He had worked them out "naer de regel van het Alphabet", found the
prescribed changes very hard to follow, and would use only "'t Alphabet van de III opgaave; beginnende met de woorden, Zo wel in, en Eijndigende voor het woord in de Fortresse".

Those words are in article 15 of the instruction for the director of Curaçao (inv. 94 scan 271, read on the image; text in `key_source.txt`): "... soo wel in | tyde van vreede als oorlog, en geduurig wel op zyne
hoede zyn ... haar ordinaris verblyff | in de Fortresse". Written down in the order in which they first occur, ij and y as one, the letters of the passage are *t ij d e v a n r l s o g u i w p z h m c k b f*:
the cipher line above (`derive_key.py`). The alphabet starts with the first letter after "soo wel in", the t of *tyde*; with those words in it, a would be s. The passage has no j, q or x, which is why j has a sign of its own and q and x none. So both sides could make the key from
a text each had in the office, with nothing secret on paper but a reference. Roell's letter itself was not found.

## How it was found

1. A search of the machine-read pages of the archive for text that is not Dutch turned up the page. The key was first built from the garbled machine text and then from a transcription of the images.
2. A second agent, starting again from the images, froze its own transcription (sha256 `27bf7a618a785b6c2216ca81f17bc17e428fa83cc2fddc270fa4b48cadadb9e5`, local only) before opening the first one or the key. It had
   recognised some common words by eye while copying.
3. On that frozen transcription, before any difference was settled, a program looked for the key with nothing but the cipher and the letter statistics of two other archives (71 million letters of machine-read Dutch from 1.05.05 and 1.05.21,
   nothing from this archive). The test plan was written first:

| test | result |
|---|---|
| 40 random starts on the whole text (212 words, 1,036 signs) | all 40 end at the same key; 24 of 24 signs as in `key.tsv` |
| the same on 20 copies with the signs shuffled | best score -1.497 a letter, against -0.755 for the letter itself |
| key from the first 106 words only | 23 signs, all as in `key.tsv`; 104 of the other 106 words come out as with the full key |
| those 106 words, share (3 letters or more) in a word list of the other archives | 85.5%; 200 shuffled keys give at most 28.9% |

`solve.py` repeats this from `transcription.txt` with any large Dutch text. With 8 million characters of 1.05.21 it gave: 40 of 40 starts, 24 of 24 signs; shuffled copies at best -1.517 against -0.746; from the first 107 words
23 signs, all right, and 105 of the other 107 words the same; known words 75.3% against at most 14.1%.

4. The writer's description and the instruction were found after all this and changed nothing in the key.

## The words not counted (5 of 214)

| word | the key gives | meant | why |
|---|---|---|---|
| 15, line R03 | *convooy* | *convooy* | the fourth sign can be c or e on the image |
| 96, line R13 | *overige* | *overige* | the second sign can be c or e on the image |
| 113, line R16 | *zull* | *zulk* | the last sign is blotted or corrected, read o or a drawn triangle; the word needs s |
| 182, line L25 | *zye* | *zyn* | the last sign is clearly v, for u: a slip of the writer |
| 191, line L26 | *defenie* | *defensie* | the sign for s is left out: a slip of the writer |

If the two doubtful signs are accepted as c, the count is 211 (98.6%). For *zull* the writer may also have meant *zulks*.

**Independent count.** An AI agent that had seen nothing of the work was given only the transcription and the key. It counted the same: 214 words, 1,036 signs, 209 words given with every sign sure, the same five not. It found five more words one letter off the usual spelling,
counted here as spellings of the writer: *zmert* (smert), *vertrouwe*, *mulaten*, *diende* and *manschapen*. Without them the count is 204 (95.3%). If four odd forms also fall (*wynig*, *zeekers*, *reekenen*, *bekoomen*), it is 200 (93.5%).
No word was unintelligible to it. It did not look at the images.
`count.py` counts from `words.tsv`, after checking it against the transcription and the key.

## Transcription

Made from the scans at 5,000 pixels. Three transcriptions were made: one by the agent that found the letter, a blind second one for it, and the frozen one described above. They differed in about ten signs (b or l, o or a, h or k, t or a) and in the
spacing of a few words. Every difference was settled on the image, by comparing the sign with sure ones of the same hand; by then the sense was known. No person has checked the signs yet.

Nithin Nagarajan, with Claude, had the whole enciphered part copied again blind from the scans and the key sought from that copy (issue #4497, 27 December 2026). All 24 signs of the key agree, and 1,032 of 1,038 signs of the text, marks included; the six differences went the way of `transcription.txt` on a second look. The three places where l and b were hard to tell apart (*is*, lines R06, R15 and L25) are the ones a person should look at. Both sources of the alphabet (inv. 611 scan 501, inv. 94 scan 271) were read again on the images and agree. The search for the scan numbers in these notes had also shown the five words not counted, so the agreement on those is not independent.
ij is written with or without dots. Two words with a very small gap (*diggvpdlv hrtuz*, *ntuhzdr tuevpz*) are taken as two each.

## The rest of the letter, and the time

- **What the ships were** (scans 115 and 116, in clear; the ships' names checked on the image, the rest from machine text). They were four French ships of the line, cut off by Rodney from the fleet of De Grasse after the fighting off Dominica on 9
  and 12 April 1782 (the Battle of the Saintes): *le Pluton* (74, "D'Albert de Rioux", that is François-Hector d'Albert de Rions), *le Marseillois* (74, Castellane de Majas), *l'Éveillé* (64, Le Gardeur de Tilly) and *l'Hercule* (74, a
  lieutenant "Coales"). They came in from 17 April, badly damaged, were given 8,000 pounds of powder, and left for Cap Français on 2 May. LixRaven also defends himself about the honours he paid the French captains, which had offended Rear-Admiral Rietveld.
- **The war.** News of the Fourth Anglo-Dutch War and of the loss of St Eustatius reached Curaçao at the end of February 1781, and all men able to bear arms were called up (H. R. Jordaan, *Slavernij en vrijheid op Curaçao*, thesis, Leiden 2012, p. 210,
  from the printed ordinances, nos. 340, 342 and 343; <https://hdl.handle.net/1887/19083>). The letter shows what was left of that a year later.
- **The writer.** He was a son of the skipper Gabriel Lixraven and Catharina de Witt, and commissary of the train and victuals and member of the Council by 1767 (States General, 1.01.02 inv. 2742 scan 50, 2745 scan 81, 2762 scan 84, machine text). The Council put him in Rodier's place in 1781 when Rodier asked to resign. In November 1781 he asked for his own discharge, being in his sixties. Johannes de Veer
  Abrahamsz. took over about 2 September 1782 (inv. 611 scan 501, image; inv. 19 scans 289 and 361 to 367, inv. 322 scan 127, machine text). A free mulatto of the same name, a ship's master, also lived on the island (Jordaan, p. 129).
- **On receipt.** The Ten took the letter for information on 16 August 1784, "berigtende den staat der zaken aldaar" (inv. 20 scan 120, machine text). No decipherment, clear copy or answer to the enciphered part was found. The register of copies
  of letters from Curaçao (inv. 322) has those of 26 and 28 May and not this one.

## Who read it before

The Company's office could read it with the instruction; no trace of a decipherment was found. Jordaan (p. 88, note 107) used LixRaven's letters of 9 March and 14 June 1782 from the same volume, for food shortages, and does not mention
this one or its cipher. J. H. J. Hamelberg's history of the islands could not be consulted. No reading, printed or online, was found, and nothing on the letter in this repository on 25 December 2026.

## Other letters in this cipher

One is known, and not found: LixRaven's secret letter of 26 November 1781, "geschreven in Cijfer". On 3 April 1782 the Ten had it placed among the secret minutes kept by their advocate (inv. 19 scan 317, machine text). It is not where those minutes should have it:
the register (inv. 41C) goes from April 1781 on scan 16 straight to 26 April 1782 on scan 17, the drafts (inv. 41G, scans 67 to 72) do the same, and the enclosures (inv. 41E) have nothing of it on scans 101 to 120, which run from
September 1780 to October 1782. The other enclosures were only sampled.
All machine-read pages of 1.05.01.02 were searched for text in this alphabet; only this letter came up.

## Transcription doubts

- 4th sign of *convooy* (R03) - read: c, or e; checked: image, decode, transcription (three AI transcriptions); not counted
- 2nd sign of *overige* (R13) - read: c, or e; checked: image, decode, transcription (three AI transcriptions); not counted
- last sign of *zull* (R16), for *zulk* - read: o, or a drawn triangle; checked: image, decode, transcription; blotted or corrected; the check of issue #4497 found it unlike the o before it; not counted

## Remaining gaps

- **Two doubtful signs** (*convooy*, *overige*) and **one blotted sign** (*zulk*) - blocker: needs-physical-access; the letter in the binding would have to be looked at.
- **Two slips of the writer** (*zyn*, *defensie*) - blocker: too-short; the signs are clear, so no better image will help. A second copy would settle them; letters from the West Indies went out in duplicate, but none was found.
- **The secret letter of 26 November 1781** is not part of this target. It should open with this key.

## Escalation

- [x] siblings: all machine-read pages of 1.05.01.02 searched for this alphabet; only this letter came up; the secret letter of 26 November 1781 was not found
- [x] clear-pages: no clear copy of the enciphered part found (inv. 20 and 322)
- [x] known-keys: the writer's own recipe (inv. 611 scan 501, inv. 94 scan 271) gives the same alphabet
- [x] print: Jordaan 2012; Hamelberg could not be consulted
- [x] key-rebuild: from the cipher alone (solve.py), 24 of 24 signs
- [x] retry: every difference between three transcriptions settled on the image

## Files

`transcription.txt`; `key.tsv`; `key_source.txt` and `derive_key.py` (the alphabet from article 15); `decode.py` (writes `decryption.txt`); `words.tsv` and `count.py`; `reading.md`; `translation.md`; `solve.py` (key from the cipher alone, with
controls); `replay.py` (for `docs/_replay.py`). No images are included; the scans are open on the site of the Nationaal Archief.
