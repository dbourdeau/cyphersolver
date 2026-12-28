# 98v.10 (f. 98v l.10-13): deciphered

Status, 27 Dec 2026: **deciphered.** 15 of 17 signs recovered from the ciphertext alone, two inferred. 51 signs, 17 letters, 12 words, all with a value.
15 of the 17 signs come out of the search. The other two, S15 and S17, occur once each and are **inferred**: S15 (د) from a
parallel epigram by Ibn Nubata, S17 (ث) from the sense and because د is then taken. No Arabist has checked the Arabic.

    S1 ل  S2 ي  S3 ف  S4 ر  S5 و  S6 ه  S7 م  S8 ا  S9 ض  S10 ط  S11 ج  S12 ع  S13 ت  S14 ق  S15 د  S16 ب  S17 ث

Output of the key (51 of 51 signs, ة written ه):

    لي · فروه · لم · ارضها · طولا · جعلت · عرضها · عتيقه · دبرتها · فاعجب · ورثت · ارضها

Pointed, four lines of short rajaz, rhyme a a b a:

    لي فروةٌ لم أرضَها / طولاً جعلتُ عرضَها / عتيقةٌ دبّرتُها / فاعجبْ ورثتُ أرضَها

> I have a fur that did not please me; / I turned its width to length. / An old one, I made it do: / now marvel, I have
> inherited its land!

The second half is also a joke in the law of slavery: عتيقة "old" is also "freedwoman"; دبّر "to manage, contrive" is also "to
promise a slave freedom at one's own death" (دبّرت العبد إذا علّقت عتقه بموتك, Lisan al-ʿArab and Taj al-ʿarus s.v. دبر); so "I inherited her
land" is a marvel, since the master who makes that promise normally dies first. أرضها is "I was pleased with it" (رضي) in line 1 and
"its ground / land" in line 4. This explanation is the project's; the compiler gives none.

## What settled S15 and S17

The proposal of 3 Dec 2026 read خبرتها and left S15 as خ, ص or س and S17 as ث or د. On 27 Dec 2026 a search of the Mamluk diwans for the decrypt's
words found this epigram of Ibn Nubata al-Misri (d. 768/1366), *Diwan*, OpenITI JK007636, page marker V01P1143:

    يا سيداً حاز المعا / لي طولها وعرضها // لي جبّةٌ رفوتُ من / ها البعضَ إذ لم أرضها // فاعجب لها عتيقةً / دبّرتُ منها بعضها

"... I have a jubba of which I darned a part, since it did not please me; marvel at her, an old one (freedwoman): I made a part
of her do (gave a part of her conditional freedom)." It has the same metre (short rajaz), the same rhyme (-ḍahā), the same kind of garment, and
لي, لم أرضها, طول, عرضها, فاعجب, عتيقة, and right after عتيقة the verb **دبّرت**.

- **S15 = د** (دبّرتها). It scans (mustafʿilun). Nobody had proposed it. The language models do not favour it: on letters seven unused
  letters score better (خ -123.5, ح, ك, ز, غ, س, ص; د -127.7), on letters and words together four (ح, خ, ك, ز; `solve_98v/slots_out.txt`). So S15
  rests on the parallel, not on the score.
  The runner-up is خبرتها "I know it well", the wording of 3 Dec. It has a pun of its own (خبر الأرض "to plough land", al-Misbah al-munir s.v. خبر), but
  no parallel, and it leaves عتيقة without its second meaning.
- **S17 = ث** (ورثت). With د at S15, ورِدت would need two signs for د. In the keyed ciphers of the volume a letter that occurs twice
  has two signs in 46 of 839 cases (5.5%; د 1 of 45; `solve_98v/homophones_out.txt`). Of the letters left, ث gives inheritance,
  which closes the joke on the freedwoman; ورحت "I went to its land" also scans and scores slightly better (-123.2 against -123.5), but is flat. This is an inference, not a proof.
- رثّت أرضُها "its ground has worn thin" is spelled with the same letters. It breaks the rhyme (Dudout, 3 Dec 2026) and is not the reading,
  though a reader may be meant to think of it.

Which poet answers the other is not known. The compiler, very probably Ibn al-Durayhim, died in 762/1361, so they were contemporaries.
Ibn Nubata's Diwan has an epigram on "al-imam al-fadil Ibn Durayhim" (`identity_ibn_durayhim.md`; the identity is not established).

## Evidence (scripts and outputs in `solve_98v/`)

- **Transcription.** Re-read on 27 Dec 2026 on the 1800 x 2600 px image of f. 98v: 51 signs, 17 shapes, 12 groups, no change. Dudout's
  separate session had got the same (3 Dec 2026).
- **Search** (`solve.py real`): a new letter 5-gram search, 300 restarts, puts لي فروه لم ارضها طولا جعلت عرضها عتيقه خبرتها فاعجب
  وردت ارضها first on both the letter model and a word model (-122.5 and -124.3; the next text -123.3 and -125.2). It gives every letter of the reading except S15 and S17.
- **The other single signs** (`slots.py`): S7, S10 and S14 also occur once. The models choose م, and ق over د by 2.7 log units; for S10 they only just prefer ط to ح (0.9 log
  units), but طولا "length" pairs with عرضها "its width", as طولها وعرضها does in the epigram.
- **The parallel did not steer the search** (`solve_without_parallel.py`): the model's training corpus contains Ibn Nubata's epigram, so
  the model was rebuilt without it. The same text came first again (-122.6 and -124.3).
- **The adopted text** (دبرتها and ورثت) scores lower than the search's own first text: -127.7 and -125.5 (`slots_out.txt`). The two inferred letters are
  not what the models prefer.
- **Real verses** (`solve.py verse`): 30 Arabic verses of the same length, enciphered the same way and searched the same way. The search returned at least 90% of the
  letters in 15 of 30 by the letter model, and in 18 of 30 by the word model or by the two together; the median was 91 to 93%, the worst 35 to 41%. So a text
  of this length usually comes back nearly whole, but not always, and a few wrong letters are normal. 300 restarts each, as for
  the cipher. These verses are in the training corpus, which helps them.
- **The cipher scores below all 30 real verses.** Their true texts score -89.0 to -120.9 on letters; the search's text for the cipher scores -122.5 and
  the adopted text -127.7. The verses had the advantage of the training corpus, and the cipher's text is very short lines of rajaz with rare words, which
  may explain it. It is still the weakest point of the statistics.
- **Shuffled signs** (`solve.py shuf`, groups 4, 7 and 12 kept): the other signs were shuffled 30 times and searched the same way, 300 restarts each. Best scores -129.1 (letters), -129.5 (words) and
  -260.4 (sum), means -135.7, -136.3 and -274.4, against -122.5, -124.3 and -246.8 for the cipher. No shuffle reached the cipher's score on any measure.
  The adopted text (-127.7, -125.5, sum -253.2) is also above the best shuffle on each.
- **The parallel is not a chance hit** (`parallel.py`): of 810,795 verses, the only stretches of three that contain three of the seven
  rarer undisputed words (فروه, ارضها, طولا, جعلت, عرضها, عتيقه, فاعجب) are this epigram, in its two copies. The four rival decrypts tested the same
  way have none.
- **The shapes of S15 and S17 in the other ciphers** (`shapes.py`) do not help, and tell mildly against both letters: S15's shape has 46 keyed uses
  elsewhere, none of them د (خ 1, ح 4, ك 3); S17's has 23, none of them ث (ك 6, د 2). Shape is a weak guide: the 13 undisputed signs whose
  shapes recur put the right letter at rank 11.2 of 28 on average (14.5 by chance), and ف, ع and ج are as badly placed as د.
- **The pun elsewhere** (`pun.py`): one other poem in the corpora joins the three ideas, a versified law text (a slave wife "inherits if she was freed"
  in time; "if he made her *mudabbara*"). So inheritance belongs with عتق and تدبير in the law, but one poem is no statistical support for ث.
- **No copy in the wider Mamluk literature** (`outside_copy.py`): 383 OpenITI works of about 750-925 AH by some twenty authors (Safadi, Ibn Hajar, Maqrizi, Qalqashandi,
  Ibn Hijja and others) were searched for the verse and its word pairs, with any letter at S17; none has it. Safadi's two lives of Ibn al-Durayhim say that the two
  exchanged riddles, and that Safadi put them in his *Najm al-dayaji fi nazm al-ahaji*. That book is not in OpenITI, and Arabic Wikipedia says
  it has not survived. The exchange itself does survive, in Ibn al-Durayhim's own *al-Muhawara al-Salahiyya fi l-ahaji al-istilahiyya* (Escorial arabe 432; ed. Muhammad
  Ayish, Beirut, Dar al-Kutub al-Ilmiyya, 160 pp.). All 160 pages of the edition's machine-read text were searched on 27 Dec 2026 (https://aljam3.com/en/42292/76584/1), also
  with the dots ignored and up to 4 letters wrong per line: the verse is not there. The text is OCR, so a badly misread line could still be missed.
- **No outside copy** of the verse itself in the first corpora (`usage.py`), as expected of the compiler's own verse (من نظمي, f. 98v l.9).

## The verse on f. 99r is another text

F. 99r opens "he solved it, wrote it out and sent it" and gives a verse on perfume in a long and a short form (62 and 50
letters). Neither fits this cipher: other group lengths, no repeated word. F. 98 ends one quire and f. 99 opens the next, and the
volume is misbound elsewhere, so a leaf with the solution of 98v.10 and the cipher of the 99r verse may be lost between them. That is
an inference: the catchword of 98v is rubbed away and cannot be read. A stain shared by 98v and 99r shows that the two pages have faced each
other since it was made, not that they always did.

## Credits

Proposed reading: Daniel Bourdeau, from a Claude search session, 3 Dec 2026. Check of signs, groups, metre and rhyme, the rejection of
رثّت, and the advice to leave the last verb open: Brice Dudout with a separate Claude session, 3 Dec 2026 (PR 1184). Parallel, S15 and S17,
and the controls: a Claude session for the maintainer, 27 Dec 2026.

## Open

- An Arabist's check of the whole, above all دبّرتها and ورثت and the slavery joke.
- S17 is inferred, and nothing in the volume can confirm it. The compiler's solution, if the leaf survives elsewhere, would.
- Ibn Nubata's epigram is cited from OpenITI's digital text; the printed edition was not checked.
- The earlier account of the 3 Dec proposal (scores -174.7 and -178.5, two blind model ratings) is in the git history of this file and in
  `profile.json`; its scripts were never deposited, and nothing here relies on it.
