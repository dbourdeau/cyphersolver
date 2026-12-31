# Hieronymus Łaski to Landgrave Philip of Hesse, Königsberg, 23 May 1532: three pages in cipher

Status: read in part (state left to the maintainers). With Łaski's own clear letter in the same file (`clear_letter.txt`, f. 42), all 298 of 298 cipher words count as read (1.000; 297 of 298 = 0.997 if the cipher's *tractantur* vs. clear *tractatur* at f40r.L21.3 is kept open); see "Recount of 30 December 2026". By the image and key alone: 266 of 298 cipher words (0.893), and 286 of 298 (0.960) when a doubtful sign is settled by the sentence. **It could be read long before us:** Łaski's own clear letter with the same text lies next to it, the Hessian chancery translated it into German at the time, and the archive deciphered it in 1878.

**Two findings are new.** The key is one that is already in this repository: the key of 11 February 1532 between the Bavarian chancellor Leonhard von Eck and Landgrave Philip ([`../eck1532`](../eck1532)). And the file is online; catalogue 562 says "Not digitised".

## What it says

Łaski writes from Königsberg for two kings at once, Francis I of France and John Zápolya of Hungary. In this letter:

- Nothing has been settled between Zápolya and Ferdinand of Habsburg.
- His plans in Silesia fell through when the Duke of Opole died. Margrave George of Brandenburg had some of the castles; Ferdinand took the rest, with the money.
- So he went to Duke Albert of Prussia, to bring him into **the league that was being negotiated in Munich**. He presses Philip to bring that league about.
- Zápolya's chamberlain reached him two days earlier. The king is marching from Transylvania to Buda with 12,000 horse. The Sultan is coming, and was at Adrianople on 24 April.
- **Philip must tell nobody about the Turks.** It could harm "our affairs, and most of all those that your lordship desires", probably the league.

## The key is Eck's key of 11 February 1532

`eck1532/key.tsv` describes a key sheet in another file of the same archive (HStAM Best. 3 Nr. 1450, images 0006 and 0008 to 0010). William L. L. Williams V published it here, and Brice Dudout read the sheet separately (PR #2804).

| | |
|---|---|
| signs whose value we had before we compared the keys | 33 |
| of these, the value agrees with the sheet | 31 (once *sch* on the sheet for our *sc*) |
| wrong before, corrected | `L` is z, not s; `OO` is n, not i |
| open before, settled by the sheet | `13` Ferdinand, `H` France, `T~` Hungary, `8` t, `Γ` rr, `+` r, `‡` nn |
| settled by looking at the sheet itself (26 Dec 2026) | `6b` is i, see below |

`key.tsv` gives the entry of `eck1532` for every sign and says how well it fits. We first compared descriptions. Andrew Beling then saved the four images of the sheet (0006, 0008, 0009, 0010), and we looked at them. Images 0006, 0008 and 0009 are three copies of the same table. The second d is a small square n without a tail, as `n'` here. The second s is a leaning stroke that ends in a small triangle, as `ZD` here (images 0006 and 0008; the third copy leaves it out). `ZD` and `n'` are thereby certain. For `Om` (e) and `W8` (ch) the value agrees, but the shape is not certain to be the one on the sheet.

**`6b` is the fourth sign for *i*, not the *b*.** The maintainers asked us to look (PR #4280). The sheet has two signs that are almost alike. Under *b* stands a small 6 with one rising stroke. Under *i*, below a small cross, stands a small 6 whose stroke turns back in a thin closed loop, like a written b. `eck1532/key.tsv` had taken the cross and this sign together as one, "cross over a 6". In Łaski's letter both places (*pecuniis*, *maii*) have the thin loop. An AI agent that knew neither the key nor the question copied the three tables and described the same difference; the comparison with the two places in the letter was made by the agent that knew the words. The two words had been counted as not given by the key; the count was 264.

So in May 1532 Łaski wrote to Philip with the key that Philip shared with the Bavarian chancellor. How he came to have it, the letter does not say.

It is **not** the key of Łaski's letters of 1529 to 1531 in [`../kaa4591b`](../kaa4591b), which catalogue 562 proposed to test: of 10 shapes that both have, none has the same value. The keys of `kaa4591`, `sperantio1534` and `wardein1537` do not fit either.

## How the cipher works

Letters have one to three signs in this letter. Double letters (ll, ss, rr, nn) and ch, sc have their own. Names of rulers are one sign. The writer leaves gaps between the words.

    f40r.L07:   mu m V 4 U    3 g    Zt m 4 π    ne 3 M    mu m U    O 3 d U M 4 π    h 4 M
                d  u b i o    e t    q  u i a    h  e c    d  u o    n e g o c i a    s i c

## The count

| of 298 cipher words | | |
|---|---|---|
| every sign is plain on the image, and the key gives the word | **266** | **0.893** |
| one sign (once two) is doubtful, and only one of the possible shapes makes sense | 20 | |
| together | **286** | **0.960** |
| the signs are plain, but the writer misspelled the word | 12 | |

- In 232 of the 266 words the two blind copies agreed from the start. In the other 34 a third look at the untouched image settled the sign.
- The 20 doubtful words are marked `[?word]` in `reading.md`. **The writing is unclear there.** `doubts.tsv` lists every shape and what it would give: for example *nam* ("for") or *tam*, *Budam* or *bunam* or *butam*.
- With the letter values shuffled 1000 times, no key gives more than 26 words (`count.py`).
- Four figures in clear (12000, 24, 23, 32), a spiral flourish for "etc." that stands twice (f40r.L01, f40v.L12; the clear letter has ".etc." at the second place), five groups struck out by the writer and a bold stroke are not counted.

**Misspelled words** (the reading mends them in brackets): *constiturum* for constitutum, *Scesia* for Slesia, *ommia* for omnia, *ascie* for ascire, *nihelominus* for nihilominus, *quecunqe* for quecunque, *Transilua* for Transiluania, *Andrinoaoli* for Andrinopoli, *nim* for nam, *aosset* for posset, *nostis* for nostris, *scribim* for scribam. He also left out *inter* after "de concordia".

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 that a cipher word spoilt by the writer or unclear on the sheet counts as read when it stands at the same place in a clear copy of the same message, with the strict key-alone count preserved beside it. Here Łaski's own signed clear letter of the exact same message lies in the same file (`clear_letter.txt`, HStAM Best. 3 Nr. 2985, f. 42, images 0038 right and 0039 left). All 32 non-plain cipher words (the 20 words with a blotted/broken sign settled by sentence context and the 12 writer misspellings) stand at their exact places between the same neighbours in `clear_letter.txt` ([clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv)).

One minor inflection difference is noted: at `f40r.L21.3` the cipher has *tractantur* (with `8` vs. `B` doubtful) where `clear_letter.txt` has singular *tractatur* (`que nunc tractatur in Monacho`). Counting *tractatur* as the writer's clear-copy correction of the plural slip gives **298 of 298 (1.000, 0 holes)**; keeping that one inflection difference open gives **297 of 298 (0.997, 1 hole)**.

| Text | Cipher words | From image & key alone | Doubtful signs by sentence | With Łaski's clear letter (`clear_letter.txt`) |
|---|---:|---:|---:|---:|
| HStAM 3/2985 ff. 40r–41r | 298 | 266 (0.893, 32 holes) | 286 (0.960, 12 holes) | **298 (1.000, 0 holes)** (297 / 0.997 without `f40r.L21.3`) |

No image was opened for this recount; every mended word is verified against `words.tsv` and `clear_letter.txt` by `python3 targets/laski1532/recount.py --check`. `decode.py --check`, `count.py --check`, and `docs/_replay.py laski1532 --check` stay unchanged and pass. `state` (`read in part`) and `reading_review` are left to the maintainers. No person has checked this recount.

## How the key was found

1. Two AI readers copied the signs separately. They did not have the clear letter, the copy of 1878 or a key.
2. A program found most of the letter values from the signs, with a language model of Latin. The rest came from the Latin words.
3. The result was compared with the clear texts, and then with the keys in this repository. That is when `eck1532` was recognised.

**This is not a clean solution from the ciphertext alone.** Someone, probably the archivist of 1878, pencilled the solution letter by letter above every line. The readers worked on images from which the pencil had been removed, but traces were left. The third reader worked on cut-outs of the untouched images. So no claim is made for step 2; the values rest on the key sheet.

One value was wrong until the comparison: the large round O (f40r.L11, f40v.L10) was taken for *i*. It is the capital form of the sign for *n*; the word is *nam*, as in the clear letter.

## The other texts of this letter

All in the same file:

| what | where |
|---|---|
| Łaski's clear letter, signed with his titles | f. 42, images 0038 right and 0039 left (`clear_letter.txt`) |
| German translation of the time, by the Hessian chancery, signed for him "hie. Lasky" | ff. 44-45, images 0040 right and 0041 (not transcribed) |
| decipherment of 1878 | f. 39, images 0035 right and 0036 left (`copy_1878.txt`) |

- The clear letter has the words that the signs shorten or spoil. It says *Rex Francie* and *princeps meus Hungarie Rex* where the cipher has one sign each; the archivist of 1878 copied the three signs for names and left them open. It has *tractatur* where the cipher has *tractantur*.
- The day of the chamberlain's arrival is *pridie* in Latin, "vorgestern" (the day before yesterday) in the German translation. Our translation follows the German.
- The archivist's signature is not certain; it may be "Wyss". The date is 10 January 1878.

## What was happening

- **Hungary had two kings** after 1526, [John Zápolya](https://en.wikipedia.org/wiki/John_Z%C3%A1polya) and Ferdinand of Habsburg. [Hieronymus Łaski](https://en.wikipedia.org/wiki/Hieronymus_%C5%81aski), a Polish nobleman, was Zápolya's envoy and had won him the Sultan's support in 1528. He signs as palatine of Sieradz and voivode of Transylvania.
- **The league.** In 1532 Bavaria, Hesse and Saxony worked with France against Ferdinand's election as King of the Romans. `eck1532` sets Eck's letters in the same months, after the Treaty of Scheyern (May 1532). Łaski's letter of 23 May shows the talks "in Monacho" while they were still open. That they are the talks that led to Scheyern is our inference from the date and the place.
- **Opole.** Duke [Jan II of Opole](https://en.wikipedia.org/wiki/Jan_II_the_Good) died on 27 March 1532 without an heir.
- **The Sultan** besieged [Kőszeg](https://en.wikipedia.org/wiki/Siege_of_K%C5%91szeg) in August 1532. The date in Łaski's letter, Adrianople on 24 April, was not checked against another source.

## Source

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv des Landgrafen Philipp) Nr. 2985, ff. 40r, 40v and 41r; images 0036 right, 0037 left and 0037 right of the archive's public viewer (digitalisate-he.arcinsys.de/hstam/3/2985/). No image is reproduced here.

**How the images were obtained.** The archive's image server asks automated programs not to fetch from it. Andrew Beling saved every page himself, in his own browser. For most pages a small script of ours had opened the browser tabs for him, several seconds apart. No program downloaded an image.

The images are black and white, from a film. A statement of the licence for this file was not looked up.

## Who read it before

- The recipient, in 1532: clear letter and German translation in the same file.
- An archivist in Marburg, in 1878.
- In print: no edition was found in a web search. A. Hirschberg, *Hieronim Łaski* (Lwów 1888), F. Küch, *Politisches Archiv des Landgrafen Philipp*, and J. Wille, *Philipp der Großmüthige von Hessen und die Restitution Ulrichs von Wirtemberg* (1882) are the places to look. **We could not see their text.**

## What was checked

- Two separate copies of the signs before the last corrections: 1502 of 1546 signs agreed outright. The 53 places with a difference were settled on enlarged cut-outs of the untouched images.
- The count, the transcription and the reading agree (`count.py --check`, `decode.py --check`, `docs/_replay.py laski1532 --check`).
- The reading was compared word by word with the clear letter and with the copy of 1878.
- An AI agent that had not built this folder copied 22 lines of `laski1532` afresh (532 signs, none with another value) and looked at about 115 of the 187 words of `cracow1532` again. It recounted both letters with its own program and compared the texts and translations. Its corrections are worked in.
- No person has checked the transcription.

## Remaining gaps

- Print check: A. Hirschberg (*Hieronim Łaski*, 1888), F. Küch (*Politisches Archiv*), and J. Wille (1882) were not seen - blocker: needs-physical-access; only seeing those prints can settle whether the letter was published earlier.

Not gaps under the PR #4889 clear-copy rule (recorded in `clear_words_2026-12-30.tsv`): the 20 words with a blotted/broken sign on the black-and-white film and the 12 words misspelled by Łaski, all 32 of which stand at their exact places in his own clear letter (`clear_letter.txt`, f. 42; noting `f40r.L21.3` *tractantur* vs. clear *tractatur*). From the image and key alone they remain holes (266 of 298; 286 with doubtful signs settled by the sentence).

## Escalation

- [x] siblings: all 65 images of the file looked at; the other cipher letter is in `../cracow1532`, in another key
- [x] clear-pages: clear letter, German translation and copy of 1878 found; two are transcribed here
- [x] known-keys: the key is that of `../eck1532`
- [x] print: web search; the three books named above were not seen
- [x] key-rebuild: not needed
- [x] retry: every doubtful and open word looked at again, enlarged, after the key was recognised

## Transcription doubts

All 20 are in `doubts.tsv`. Those that matter most:

- `+` (f40r.L18, *declararem*) - read: + (r); checked: image, decode, transcription; or a plain cross (i), or a cross over a loop (e). The middle is a blot; the r on the sheet has a small loop there, the i has none
- `n'` (f40r.L16, *dominum*) - read: n' (d); checked: image, decode, transcription; or a small square (h)
- *dominacionem* (f40r.L20) - read: Z 4 (m i); checked: image, decode, transcription; the ink of the two signs has gone but for traces; without them *donacionem*
- `8` (f40r.L21, *tractantur*) - read: 8 (t); checked: image, decode, transcription; or B (r)
- `OO` (f40v.L10, *nam*) - read: OO (n); checked: image, decode, transcription; broken; or g (*tam*)
- `‡` (f41r.L16, *anno*) - read: ‡ (nn); checked: image, decode, transcription; bars over a round d; with d it is *ago*, as in the copy of 1878
- *doi* (f41r.L12) - read: do.i for dominacioni; checked: image, decode, transcription; the writer struck out one sign between o and i

## Related

- [`../eck1532`](../eck1532): the same key, used by the Bavarian chancellor. Maintainers may wish to add a line there that points here.
- [`../cracow1532`](../cracow1532): the second cipher letter of this file, in another key.
- [`../kaa4591b`](../kaa4591b): Łaski's earlier letters, in another key.
