# csatreasury1864: four Confederate Treasury telegrams in cipher, May 1864 to January 1865

Status: **read** (73 cipher words: 64 straight from the key, 9 with a slip on the form, mended, marked and given by the decipherment or translation of the time; 0 holes). From the image alone, without two words that rest on a sign the image leaves open (*sell*, *of*): 62 of 73 straight from the key.

**Not a new solution.** All four were read at the time, and the decipherments or translations are in the same files: the Signal Bureau's decipherment of the Ingersoll telegram (December 1864), and clerks' translations of the other three. What this folder adds is the transcriptions, the keys as applied, a word-by-word check against the period copies, and two facts about the keys: the Duncan-Memminger exchange of May 1864 uses the key **FIGHT AND CONQUER**, which we have not found in any list of Confederate keys we could check, and Wagner's telegram of January 1865 uses COME RETRIBUTION with the table worked backwards.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [modern English](translation.md) · [decode.py](decode.py) · [control.py](control.py) · [sources](sources.tsv)

## The telegrams

National Archives, M499, *Letters Received by the Confederate Secretary of the Treasury, 1861-1865* (catalog pages as numbered in the online viewer; links and checksums in [sources.tsv](sources.tsv)).

| Label | Telegram | Pages | Key and rule | Cipher words | Straight from the key | Period copy |
|---|---|---|---|---|---|---|
| duncan | John W. Duncan, Depositary, Atlanta, to C. G. Memminger, Secretary of the Treasury, 21 May 1864 (docket 24 May) | [roll 17, p. 681](https://catalog.archives.gov/id/641505418?objectPage=681) | FIGHTANDCONQUER, plain = cipher + key | 12 | 9 | translation p. 680 (filmed again as p. 682) |
| memminger | Memminger to Duncan, Richmond, 24 May 1864 (office copy) | [roll 17, p. 683](https://catalog.archives.gov/id/641505418?objectPage=683) | FIGHTANDCONQUER, plain = cipher - key | 7 | 7 | translation p. 684 |
| ingersoll | A. J. Ingersoll, Mobile, to G. A. Trenholm, Secretary of the Treasury, 20 November 1864, received at Richmond 10 December | [roll 28, pp. 16-17](https://catalog.archives.gov/id/641513172?objectPage=16) | COMPLETEVICTORY, plain = cipher - key | 20 | 16 | Signal Bureau decipherment p. 14 |
| wagner | T. D. Wagner, Charleston, to Trenholm, 26 January 1865, "appd Comd. Lt Gen Hardee" | [roll 55, pp. 188-192](https://catalog.archives.gov/id/641532959?objectPage=188) | COMERETRIBUTION, plain = cipher + key | 34 | 32 | fair copy p. 187 |

Each telegram is partly in clear. Only the words in cipher are counted (README, Conventions).

## What they say

- **Duncan, 21 May 1864:** "In case of danger where shall I move funds and bonds in office?" Memminger answered on 24 May: "Telegram received. If necessary move to Augusta." The translation of the reply (p. 684) has "Atlanta" struck out and "Augusta" written. Duncan was the Treasury depositary at Atlanta; the date falls in the third week of Sherman's advance on Atlanta (general knowledge, not from these files).
- **Ingersoll, 20 November 1864:** "Am I authorized to sell the blockade steamers on the terms agreed upon with you, namely cost of boats, full cargo to be allowed free from any restrictions, and the government to open the obstructions to let them out? Army cypher & answer." The docket (p. 13) reads "Asks as to selling the three Steamers". Trenholm could not read it. On p. 15 he wrote in pencil "Can you construe this dispatch for me?"; below, over the signature J. A. Campbell (the Assistant Secretary of War, by our identification), "I am not able to decipher the dispatch"; then "Chief Signal Bureau please decipher this message for me. G. A. Trenholm Secy Treasy, Dec 12 1864". The decipherment on Signal Bureau paper is p. 14. Which three steamers, and what Trenholm answered, are not in the file.
- **Wagner, 26 January 1865:** Wagner reports that, on Trenholm's letter of the 10th, he sent Welsman to Augusta; a party inside the enemy's lines had written to the general commanding, who would not let Welsman meet anyone; Wagner asked that the party be allowed to meet him on the Salkehatchie on Saturday, under a flag of truce. He asks to be relieved of the duty because his own opinion on the subject differs from the government's, and proposes his "friend and copartner Welsman" in his place. What the business with the party in the enemy's lines was is not said; Trenholm's letter of 10 January was not found.

## The keys

Vigenère on the 26-letter alphabet. The key phrase runs on through the letters of the cipher groups and skips the clear words; it starts afresh with each telegram (key.tsv). Three Confederate keys are well known: MANCHESTER BLUFF, COMPLETE VICTORY and COME RETRIBUTION (Kahn, *The Codebreakers*, as quoted by the accounts below; we have not checked the book itself).

- **COMPLETE VICTORY** (Ingersoll) was already known for autumn 1864 ([maury1864](../maury1864/NOTES.md), 13 November 1864; the Taylor telegrams, [taylor1865](../taylor1865/NOTES.md)). Used the normal way.
- **COME RETRIBUTION** (Wagner): the known keys used the normal way gave nothing. A period-15 solver with the word breaks known (the clear words mark them) picked out key letters that are COME RETRIBUTION subtracted from zero: the encipherer had worked the table backwards, taking the plain letter in the body and the cipher letter at the side. Read before the fair copy (p. 187) was opened.
- **FIGHT AND CONQUER** (Duncan and Memminger): no known key fits. The same solver's best result at period 15 began "in case ... where shall i"; those words give the key letters FIGHTANDCONQUER. Found before the translation (pp. 680/682) was opened. Duncan worked the table backwards (plain = cipher + key); the office copy of Memminger's reply uses it the normal way, and all 40 of its letters come out (this reply was decoded after its translation, p. 684, had been seen). The same key in both directions on two telegrams of two writers is what fixes it. Like the three known keys it has fifteen letters.

Where FIGHT AND CONQUER has been looked for (27 Dec 2026): this repository (gh search code, pull requests and issues; nothing); our project's files (nothing); the key lists that quote Kahn, *The Codebreakers*, and other accounts online (Wikipedia, "Vigenère cipher"; the Cipher Museum's page on the Confederate Vigenère, which adds MY OLD KENTUCKY HOME for Buckner; three web searches for the phrase with "cipher", "key" and "Confederate"): not found. The printed books themselves (Kahn; Gaddy's articles; the Official Records) were not searched page by page. So "not found in print" means only as far as these checks go.

Random-key control (`python control.py`): for each telegram, the letters of the reading its key gives, against the best of 20,000 random keys of the same length and rule:

| Telegram | Letters | Key gives | Best random key |
|---|---|---|---|
| ingersoll | 108 | 103 | 35 |
| duncan | 47 | 43 | 14 |
| memminger | 40 | 40 | 14 |
| wagner | 183 | 180 | 62 |

`docs/_validate.py` is not used: with the key letter part of each cipher type, the 378 cipher letters fall into about 210 types (1.8 letters a type), and four telegrams in three keys and two rules; its token model does not fit a polyalphabetic cipher of this length.

## The nine mended words

Each is a slip on the form (in sending, receiving or copying), not a doubt of reading; each word is given by the period copy.

| Telegram | Cipher | Key output | Reading | What the image shows |
|---|---|---|---|---|
| ingersoll | NHQPXIKW | lteamers | [s]teamers | first letter heavily overwritten, N or W; s needs U |
| ingersoll | FUHR | uqon | u[p]on | third letter h, firm; p needs T |
| ingersoll | WEKKJ | largo | [c]argo | first letter w; c needs N |
| ingersoll | ICUHDLUXBSIA | restrwjtions | restr[ic]tions | letters 6-7 read l u; ic needs X N |
| duncan | ZHNIK | shalm | sha[ll] | k; l needs J |
| duncan | I ONDQ | b oags | bo[nd]s | the word runs over two groups; nd needs A A |
| duncan | UN | ia | i[n] | n, certain; n needs A |
| wagner | ILWL | ment | me[e]t | w, certain; the same word earlier is ILNL, exact |
| wagner | CAJAAJTWFS | eovernmnnt | [g]overnm[e]nt | certain; g and e need E and N |

Not counted as slips: in Memminger's reply a superfluous i after TSPUC and a struck letter after UXCRV (the key does not move on either; transcription marks them ( ) and < >); in Wagner's telegram the pair KW written twice in ACGZWKWKWO (*opinions*; the second KW is marked superfluous). Wagner's clear "a" before CYDHU is a clear word followed by a separator.

## Transcription doubts

The Ingersoll telegram was copied twice: by the agent that decoded it, at full size, and blind by a second agent from the images alone before any decoding (doubts with all the shapes the ink allows, written before decoding). The Duncan and Wagner telegrams are given here as the blind second reader copied them, first shape throughout. Memminger's reply has one reader.

- A/u (Ingersoll, first group, first letter) - read: u; checked: image, decode, transcription; A is the blind reader's first shape, u the first reader's. Two open strokes, the first taller. u gives *sell*; the key is COMPLETE VICTORY, established elsewhere, and the decipherment of the time has *sell*. Counted as read under the project's context rule; not counted in the image-only figure.
- C/b (Ingersoll, CW, *of*) - read: C; checked: image, decode, transcription; "really open" on the blind copy. C gives *of*; same reasoning; not counted in the image-only figure.
- I/J, q/g, s/e/o, h over s (Ingersoll, the start of ICUHD... and IHJVP..., XHSKMP) - read: the first shape; checked: image, decode, transcription; it gives the word.
- i/e/c and g/q (Duncan, group 10, I written over or blotted as e; groups 4 and 11) - read: the first shape; checked: image, decode, transcription; the word in which the I stands (*bonds*) is mended in any case.
- c/e, q/g, u/a, r/z (Wagner, throughout) - read: the blind reader's first shapes; checked: image, decode, transcription; the distinctions are explained in the copy. They give every word except the two slips. The first reader at full size differed at nine letters (e.g. UGZOVWU for UQZOVWU), all at letters the blind copy lists as doubtful; the blind copy is used.
- v/t struck through (Memminger, after UXCRV) - read: struck, not counted; checked: image, decode; a v or t with a stroke through it; "2d" (?) struck through before the first group.

What the image-only figure rests on: the 62 of 73 uses the blind first reader's rules for the Wagner and Duncan hands: q where the return stroke rises on the right of the stem and ends free, g where it loops left and crosses it; r a "2" with a pointed or round top, z one with a flat top bar. The independent checker did not find q and g reliably distinct at first look. If those shapes are treated as open, the image-only figure falls further (at least *danger*, *Welsman*, *in* and *the*); the key picks the transcription's shape in every such place.

## Differences from the period copies

- Wagner: the fair copy (p. 187) has "opinion" for the cipher's *opinions*, and spells the partner "Wellsman" (four times) where the cipher gives WELSMAN each time. The spelling of the name is not otherwise settled here; the reading follows the cipher.
- Ingersoll: the decipherment (p. 14) writes a question mark after *out*. The lone "h" written in clear after "authorized" stands where "to" belongs.
- Duncan: pp. 680 and 682 are one translation filmed twice (same hand, same text and line breaks, both dockets; film counters 0670 and 0672), not two translations.
- Memminger: the translation (p. 684) has "Atlanta" struck out and "Augusta" written.

## What was checked

An AI agent that built none of this checked the folder on 27 Dec 2026: it copied Duncan's telegram (p. 681, whole) and lines 2-6 of Wagner's first sheet (p. 188) blind before opening the transcription. There were four disagreements (g/q twice in Duncan, r/z and g/q in Wagner); in each the key selects the transcription's shape. It re-ran decode.py, control.py and docs/_replay.py, reproduced the four key outputs with its own script, and checked the keys and the nine mended words on the images. Its corrections (pp. 680/682 one translation; *Wellsman* in the fair copy; the order in which p. 684 was seen) are in. No person has checked the images.

## Checks

```
python targets/csatreasury1864/decode.py --check     # decryption.txt is the key output; the 9 differences are as declared
python targets/csatreasury1864/control.py            # random-key control above
python docs/_replay.py csatreasury1864 --check       # reproduces (every difference marked)
```

## Who read them first

The Confederate Signal Bureau (Ingersoll, December 1864) and the Treasury's own clerks (the other three, May 1864 and January 1865). Their copies are in the files. No later publication of these telegrams was found (web searches of 26-27 Dec 2026 for the names and the key phrase; this repository searched for Trenholm, Memminger, Ingersoll, Welsman, Salkehatchie and M499 on 27 Dec 2026; the only hit, north1863, mentions Trenholm's firm, not these telegrams).

## How the pages were found

A screen of the machine text of all 57 rolls of M499 on the National Archives catalog (39,828 catalog pages in 55 rolls, plus rolls 28 and 54), one request every 10 seconds, looking for rows of single letters and "=" separators on telegraph forms; a second pass ranked telegraph forms by their share of non-words and found the Memminger copy. Pages with poor machine text can still be missed.

## Remaining gaps

- Which three steamers, and Trenholm's answer to Ingersoll: the Treasury's register of telegrams sent (NAID 7111101) ends 30 July 1864 and is not online. Needs the archive. Not a gap in the reading.
- Trenholm's letter of 10 January 1865 to Wagner, and what the meeting with the party in the enemy's lines was about: not found in roll 55. Not a gap in the reading.
- Whether FIGHT AND CONQUER is in print: the printed key lists (Kahn, Gaddy) were checked only through the accounts that quote them.

## Credits

Read at the time by the Confederate Signal Bureau and Treasury clerks. Found, transcribed, keys applied and recovered, and checked against the period copies by Andrew Beling, with AI agents (Claude Opus 5.5 agents of 26-27 Dec 2026: the M499 screen, the solver, the blind copy, this folder). No person has checked the images or the reading.
