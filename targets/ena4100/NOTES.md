# JTS ENA 4100.7b: the "secret" lines in a letter from Qus are probably Berber in Hebrew letters (catalogue 2883)

Status: finished (28 Dec 2026). Not a cipher: probably Berber written in Hebrew letters. 22 of 28 words have a form and a sense that fit, 3 are doubtful, 3 are not explained. Not yet seen by a Berberist or a reader of Geniza hands.

Jewish Theological Seminary Library, New York, ENA 4100.7b, recto (Princeton Geniza Project 11951). Letter of a son in Qus
(Upper Egypt) to his mother, Judaeo-Arabic, undated; the usual range of such letters is the 11th to the 13th century. PGP: lines 7-12 are "a cipher ... probably this is also
in Judaeo-Arabic ... Needs examination/decipherment" (noticed by Oded Zinger). Alan Elbaum's blog post of 2022 calls the passage
incomprehensible and notes that almost all the words begin with alef. No earlier reading known (searches of 15 and 17 Nov and 28 Dec 2026).

Image: `https://iiif-cloud.princeton.edu/iiif/2/9b%2Fdc%2Fd9%2F9bdcd9be1aed4b108412a7faffee4438%2Fintermediate_file/full/full/0/default.jpg`
(5428 x 7230 px). Two crops are kept for the page (docs/ena4100_lines.jpg, docs/ena4100_lead.jpg).

## Reading

Lines 7b-12 (`transcription_d.txt`, `reading.txt`, `translation.txt`, word by word with evidence in `words.tsv`):

    7b  אדאך אמאלג                          ad-ak ammal-egh                      I will tell you
    8   איס אוזנגך אדוכלת תכור אן אל         is uzn-egh-ak [adukelt?] tkur n      that I have sent you [...], it is full of
    9   אלכרקטאר אד אדירת אן אלמרקד          al-[kharqata.?] ad [adirt?] n al-marqad   [...] and [...] of the bed
    10  אד סנאת אן אלמכדאת אדתן תאגט         ad snat n al-mikhaddat ad-ten t-agh-ed    and two pillows. You will get them
    11  אזג אודאי או יאוי תדארט איו          zzeg uday [u/an] yawi taddart-iw     from the Jew [...] he brings (to) my house
    12  אויתן גורך אל אוצלג                  awi-ten ghur-ek al awsel-egh         take them to your place until I arrive
        אין שא אללה                          (Arabic) in sha Allah                God willing

The passage sits between "may God bring near the meeting" and "if a letter to us is sent, send it to Qus", and ends in the Arabic "God willing".

Spelling: gimel is gh, full vowels are written (alef, yod, vav). The writer spells gh the same way in his Arabic: גטבאן = ghadban "angry" (line 15), ואבלג = ablagh (line 2).
Tet stands for the emphatic d in גטבאן, but אפצל = afdal (line 2) has tsade, and in the Berber lines tet has that value only in the retouched word תאגט; in תדארט it is a plain t. So tet proves little.
The אל at the end of line 8 is repeated at the start of line 9 and is counted once. "Who" and "to" in line 11 are supplied in the translation; a Berber relative clause would normally have a participle.
A word that begins with a vowel
must begin with alef in Hebrew letters; many Berber verbs and particles do, others (n "of", d "and", zzeg "from") need a short vowel before the consonant, and three alefs are the Arabic article. That explains the alefs.

## Why Berber

1. **Endings that come back.** The ending -gh "I" three times (אמאלג, אוזנגך, אוצלג), -k "you" three times
   (אדאך, אוזנגך, גורך), -ten "them" twice (אדתן, אויתן), the frame t-...-d "you (do)" once, n "of" three times (אן), once after the numeral "two".
2. **Blind transcription.** A separate AI reader (`transcription_blind.md`), given only the image and not told of any language, read
   nearly the same letters. Its text was used for the test below.
3. **Language test** (`language_test.py`, `language_test_output.txt`). 20 words of three or more letters of the blind text, in its own word division, were matched with the
   30,000 commonest forms (single words and joined pairs) of 21 language samples from Tatoeba, against 60 shuffled copies. Matched / shuffled mean / z: Standard Moroccan
   Tamazight 9 / 4.0 / 3.9; Kabyle 7 / 3.3 / 3.2; mixed Berber 7 / 3.5 / 2.9; Tashelhit 7 / 4.4 / 2.0; Tarifit (small list) 4 / 2.7 / 1.1.
   Best of the 16 others: Kurdish 4 / 1.6 / 2.5, Azeri 2.0, Turkish 1.6, Indonesian 1.4; Hebrew 0.6, Arabic 0.5.
   Caveats: Kurdish and Azeri come close to the weaker Berber samples; the spelling rules of the test were written after Berber had been proposed; some matched forms are not the
   words read here (tajjt and udggi for tagh-et and uday in the Moroccan sample). A first run had used our word division in line 11 (10 of 21, z 4.1).
   Control on the clear lines of the same letter (51 words, 40 shuffled copies, `language_test_clear_lines.txt`): Arabic 28 / 7.3 / 9.3, Hebrew 14 / 8.2 / 2.6, mixed Berber 5 / 3.6 / 1.0,
   Kurdish 1.0, Standard Moroccan Tamazight 0.1, Turkish -0.8. So the test finds the right language there, and Berber does not score by itself.
4. **Letters** (`letters_blind.md`). Loose signs sorted by a reader who did not know the question: all ten known alefs and gimels sorted
   right, and the nine doubtful ones fell as the Berber reading needs; of nine known he's and tavs all five he's were sorted right but only two of four tavs; the seven tavs of the passage went with the tavs.
5. **Dictionaries and grammars** (`dictionary_notes.txt`, `words.tsv`), checked by an agent told to look for objections: most words are attested with the
   sense given. It put the language at about 80 %, and the wording of lines 8-10 well below that of lines 11-12. These are its estimates, not a measurement.

## What changed since 17 Nov 2026

On 17 November Berber was proposed, tested and withdrawn. The transcription then had אויהן for אויתן, אועלג for אוצלג, האגה for תאגט, and did not separate the second
form of alef from gimel. The test then gave Berber no more than Turkish or Indonesian. With the new letters lines 7b-10 give words as well.

## Against it

- **"You" is masculine.** -k in אדאך, אוזנגך and גורך. Berber says -m to a woman, and every variety opened keeps the difference (Siwa, Awjila, Nafusa, Ghadames).
  The letter is to the mother. Perhaps these lines speak to a man of her household, or to the man who read the letter to her. Not solved.
- **No one variety fits every word.** *is* "that" and *zzeg* "from" are Moroccan; *tkur* and the way the endings are joined look eastern (Ghadames, Awjila, Djerba). Siwa and Awjila
  are excluded by "house" and "until". No dialect is claimed.
- *ad* normally takes another stem than *ammal*; after *is* the pronoun should stand before the verb.
- **No Berber written by Jews is known before the early 19th century** (Chetrit). This would be older by centuries.
- *adukelt*, *al-kharqata.* and *adirt* are not explained. Guesses only: Arabic *dawkhalla* "palm-leaf basket"; *khirqa* "cloth".

## Transcription doubts

- lines 7b, 11 and 12, second alef or gimel (nine places) - read: as in `transcription_d.txt`; checked: image, decode, independent transcription, blind sorting of loose signs
- line 12, אויתן - read: ת, not ה; checked: image, decode, independent transcription, blind sorting (the foot lies flat and long)
- line 9, last letter of אלכרקטא. - read: ר, or ד or ך; checked: image, decode (no word either way), independent transcription
- line 10, second alef of אלמכדאת - read: א, may be נ; checked: image, decode (mikhaddat, "pillows"), independent transcription
- line 10, last word תאגט - read: ט retouched and blotted; checked: image, decode, independent transcription (also תאלגט possible)
- line 11, או - read: ו or final ן; checked: image, decode (doubtful either way), independent transcription
- line 11, תדארט - read: ד and ר nearly alike here; checked: image, decode, independent transcription (which has תרארטא)

## History: the attempt of 17 Nov 2026 (superseded)

The transcriptions a, b and c below read several letters wrongly; see "What changed" above.

### Transcription (`transcription.txt`), a first reading, NOT reliable

Read by the model from full-resolution crops. The hand is large and crude. The passage starts in the second half of
my line 7 (after the stain) and ends with my line 12; line 13 onward is clear text again ("... and we have had no
letter from you since the day Abu Mansur left ...").

    7b  אדגך אתגלב
    8   אים אוחעך ל אורכבר – תכור א
    9   אלכררקאנך אל אדיר ( אן אלמרלד
    10  אל סנאר אן אלמרדנה אולדן האגה
    11  אזג אולגי אן יאני פרגרווג יו
    12  אוירן ערך אל אועלג אי טג אלה

Known weak points of this reading:

- ת in this hand looks like ר plus a short stroke, or like ה (compare כתאבי in line 1 and כתאב in line 14). So
  אתגלב may be ארוגלב or אולגלב, תכור may be הכור / הבור, אורכבר may be אתכבר, האגה may be תאגה.
- ש looks like ע or like ין (the clear line 13 opens ואיש, which I first read ואין). So אוחעך may be אוחשך and
  אועלג may be אושלג.
- ר / ד / final ך, ב / כ, ו / ז / נ are often not separable. אלמרדנה may be אלמדינה.
- I could not read the clear lines 1-6 and 13-16 fluently either, which is the measure of how far this
  transcription can be trusted. A reader of Geniza semi-cursive must redo it before any test below counts.

### What the reading shows, as far as it goes

- 31 words, 22 of them beginning with א; the others begin with ה/ת, י, ע, ס, ט, פ.
- אל (five or six times, both as the ligature joined to the next word and as a separate word) and אן (three or four
  times) stand where the Arabic article and the particle "that" would stand. The frame looks like Arabic syntax with
  the content words replaced.
- Five words have the shape או + three letters + one more letter: אוחעך, אולגי, אולדן, אוירן, אועלג.
- Letters: ל, ר and ג are each near 10 % of the passage, far above their share in Arabic; ת, ש, פ, צ, ק, ח, ס, ז, ט
  are absent or occur once. If this holds on a better transcription, the content words are not Arabic words with
  their letters rearranged.

### Hypotheses tried (by hand, on the reading above)

| Hypothesis | Result |
|---|---|
| Each word reversed | No Arabic. The או- words become words ending in -וא, like plural verbs, but the roots are not words. |
| Whole lines reversed | No Arabic. |
| First letter replaced by א and moved to the end (or last letter moved to the front) | No Arabic beyond chance hits (רדי, גד). |
| א as a null, removed everywhere | No Arabic. |
| Letter rearrangement of any kind | Unlikely on the letter counts (above). |
| Monoalphabetic substitution | Unlikely: 70 % of words would begin with one plaintext letter (Elbaum's point). |
| Another language in Hebrew letters: Coptic, Berber, Nubian, Greek, Persian, Turkic, Romance, Tulu | Single words can be matched in several of them (which shows how weak such matches are); none gives a phrase, and the near absence of t, s, sh and p/f fits no natural language I know. |
| Ordinary colloquial Judaeo-Arabic, misread | Not excluded for parts: אים אוחשך could be a phrase of longing. Zinger and Elbaum, who read such hands daily, call it a cipher. |

No test was run by script: the transcription is too uncertain for a wordlist test to mean anything.

### Same day, second pass: tests on a word list, a second transcription, and a Berber hypothesis

### Scripted tests (negative)

A Judaeo-Arabic word list was built from the Princeton Geniza Project's public text corpus
(`github.com/princetongenizalab/pgp-text`, 4,443 Judaeo-Arabic files, 1.35 M words, 98,000 types; PGP 11951 itself is
not in it). In that corpus 22 % of words begin with א; in the passage about 70 % do. About 75 rules (reversal,
rotations, alef stripped, alef as a null, atbash, albam, 21 alphabet shifts with and without א and ל fixed) were
applied over a letter-confusion lattice of the first reading and scored against the list, with shuffled-letter
controls. No rule scores above its control (best 13 hits of 21 against 8.5 by chance, with implausible words).
Web searches for a later reading, for the Bohak-Zinger-Elbaum publication and for an Arabic word game of this
shape found nothing.

### Second transcription (`transcription_b.txt`)

An independent reading by a subagent, with alternatives. What it changes:

- The hooked S-shaped letter I read as ג is ג in אלגמע but is also the **word-final alef** of the clear lines
  (סוא, נרא, שא). The surplus of ג in my first reading is therefore not real.
- The short word I read אל in lines 9 and 10 has no ascender: it is **אר**.
- Line 12 ends in plain Arabic: **אין שא אללה**, "God willing". The secret stretch ends just before it.
- A horizontal stroke follows a letter four times (lines 8, 9, 10); kept as a possible divider.

### Hypothesis: the passage is Berber written in Hebrew letters (NOT verified)

With those corrections, and ע / ג standing for gh, the end of the passage gives a connected sentence in Berber
(Tamazight of the Moroccan type):

| Hebrew letters | Berber | Meaning |
|---|---|---|
| אזן (line 11; ז/ו and נ/ג uncertain) | azn | send (imperative) |
| אודאי | uday | a Jew |
| אן יאוי | a(n) yawi | who will bring / to bring |
| פרגר... | ? | object, unread |
| אויתן (line 12; the fourth letter is ר, ה or ת) | awi-tn | take them / keep them |
| ערך | ghr-k | with you, at your place |
| אל | al | until |
| אועלג | ughulgh | I return |
| אין שא אללה | in sha Allah | God willing (Arabic) |

"Send a Jew to bring [...]; keep them with you until I return, God willing." Other words fit Berber particles: אדאך
(line 7) = ad ak, future particle with "to you"; אר (lines 9, 10) = ar, the present-tense particle or "until";
איס (line 8) = is, "that / is it that". This also explains the alef-initial words (Berber particles a(d), ar, is, al, verbs
and nouns beginning with a vowel) without any cipher.

Against it, and to be checked: it rests on about 12 of 31 words; lines 8 to 10 are not read; my Berber is from
general knowledge, with no dictionary or grammar opened; Berber should show many t and n, which the transcriptions
show only if several ר are ת (possible in this hand, not shown); a Jewish family letter in Berber of this period
would be very unusual, so the claim needs a Berberist and a Geniza palaeographer before it is stated anywhere as a
reading. Single-word matches were found for other languages in the first pass; what is different here is one connected clause
that suits the letter (a son away from home, a mother keeping goods).

### Third pass, same day: dictionary check of the Berber words, lines 7 to 10 retried

Checked against sources (17 Nov 2026):

| Word | Source | Result |
|---|---|---|
| uday "Jew", pl. udayn | en.wiktionary `uday` (Tashelhit, Kabyle) | confirmed |
| azn "to send" | en.wiktionary `azn` (Tashelhit) | confirmed |
| awi "to take, to bring" | en.wiktionary `awi` (Tarifit, Senhaja); Kabyle grammar (awi-d "bring") | confirmed |
| ad, future particle | en.wiktionary `ad` (Tarifit) | confirmed |
| aghul "to return" | Leiden study of Rif Berber, cited through a web search summary: "Moyen Atlas aɣul, kabyle uɣal", used for "revenir" | confirmed for the Middle Atlas; the source itself was not opened |
| ghr "at, to, towards", al "until" | Wiktionary ⵖⵔ (Central Atlas Tamazight), with al as a synonym of "until", through a search summary | confirmed; page not opened directly |
| -tn "them", ghr-k "at your place", ughulgh "I returned" (1 sg. -gh) | standard Berber morphology, from memory | not checked in a grammar |

So every word of the proposed clause exists with the proposed meaning, and aghul and al together point to
the Tamazight of central Morocco rather than to Tashelhit or Kabyle.

Problems found:

- **Gender.** ghr-k and ad ak are masculine "you". The letter addresses the writer's mother, where Berber would use
  -m / am. Either the Berber lines speak to someone else (line 1 may mention a brother), or these two readings are
  wrong. This is the strongest objection so far.
- "al ughulgh" uses the past stem after "until"; whether that is the expected form was not checked.
- The end of line 11 (..י ו after a hooked letter) may be a possessive "my" (-inu / -iw), not established.
- Lines 7b to 10 were retried from enlarged crops with Berber in mind and are **not read**. Fragments that may
  matter: אור in line 8 (ur, "not"?), בכור in line 8 (Hebrew "firstborn"?), אלמכרוב / אלמכתוב in line 10 (Arabic
  al-maktub, "what is written"?), אלמ.לך in line 9 (al-malik / al-mulk?). None of these is more than a guess.
- No Berber text in the Geniza turned up in a web search; not searched in PGP or in the Berber literature
  (van den Boogert on medieval Berber; Chetrit on Judaeo-Berber).

Standing: one clause of eight words that is lexically sound and fits the letter, a masculine-pronoun problem, and
two thirds of the passage unread. Still a hypothesis.

### Fourth pass, same day: the Berber hypothesis measured. It does not hold up.

**Third transcription and consensus (`transcription_c.txt`).** Read from the red channel divided by a 40-px blur
(the stains nearly vanish), then adjudicated against readings A and B. Changes that matter:

- line 11, first word: the last letter is the gimel of אלגמע, not nun: **אזג**, not אזן. "azn, send" falls.
- line 12, first word: the fourth letter is he (arc plus detached stroke), not tav: **אויהן**. "awi-tn" falls.
- line 12, second word ends in a certain final kaf (ערך or טרך); fourth word ends in gimel or nun (אועלג / אועלן).
- line 11, third word is אן or או; the long last group of line 11 is one word of about nine signs.
- אר in lines 9 and 10 is confirmed (no ascender), with ד as an alternative to ר.
- The hooked S-form is the clear lines' final alef; whether it is alef or gimel inside a word cannot be decided.

**Measurement against control languages.** The 20 words of three or more letters were matched phonetically
(full vowels written with א ו י as in medieval Berber spelling, one unwritten vowel allowed, ע or ג for gh) against
the commonest word forms of four Berber varieties and seven unrelated languages (Tatoeba sentence sets), each with
60 to 200 controls in which the letters after the initial alef are shuffled.

| Word list | Language | Matched of 20 | Shuffled mean | z |
|---|---|---|---|---|
| 9,000 forms | Indonesian | 6 | 3.2 | 2.6 |
| | Turkish | 8 | 5.8 | 1.8 |
| | Tashelhit | 7 | 5.3 | 1.6 |
| | Standard Moroccan Tamazight | 7 | 5.6 | 1.2 |
| | Berber (mixed) | 6 | 4.9 | 1.0 |
| | Italian | 5 | 4.3 | 0.7 |
| | Kabyle | 6 | 5.2 | 0.6 |
| | Hungarian, Hausa, Finnish, Spanish | 3 to 6 | | -0.9 to 0.5 |
| 50,000 forms | Turkish | 10 | 7.0 | 2.1 |
| | Kabyle | 8 | 9.1 | -0.7 |
| | Berber (mixed) | 8 | 9.7 | -1.2 |

Berber does not stand out from Turkish or Indonesian, which nobody proposes. The Berber forms that match are
is, yawi, ghur-k, ughulgh / ughalgh and (large list only) uday; in lines 7b to 10 only is matches a common form.
The word-game and shift rules, rerun on the consensus text against the Judaeo-Arabic list, again give nothing above
their controls.

**Spelling and grammar (van den Boogert 2000 and Brugnatelli 2011, both opened by a subagent).**

- For: medieval Berber in Arabic script writes full vowels plene and initial a-, i-, u- as alif, alif-ya, alif-waw,
  which is how אודאי, יאוי and the alef-initial words would be spelled. "al, until" is attested in medieval Eastern
  Berber and in modern Central Atlas Tamazight.
- Against: -k is masculine and the addressee is the mother (ולדתי, confirmed; nobody else is addressed); "an" before
  y- is unattested (a or ay expected); the perfective after "until" is unexpected; "bring" needs the particle d;
  gh would be written both ע and ג in one word; Berber prose should show many words beginning with ת and a free
  נ "of", and this passage has almost none; the vocabulary is Moroccan while the Berber-area Jews known on the
  India route are Nafusi; no Jewish writing in Berber is known before the 19th century (Chetrit).

**Context (clear lines and verso, read by a subagent).** The secret stretch follows "may God bring the reunion
near, soon, God willing" and is followed by "no letter has reached Qus since Abu Mansur travelled from you". The
writer says "we" throughout. No goods, money, messenger or place of origin is mentioned. The verso is a separate
Arabic-script note to several people ("since the day I left your town"), with no key. PGP: no document described as
Berber; ENA 3907.9 (PGP 10025) is a letter of an Abu Mansur about leaving Qus; ENA 4100.7a (PGP 12433) is a small
letter fragment whose hand was not compared.

**Verdict.** The Berber reading is withdrawn as a working result. What survives is weaker: the passage is written
plene and vowel-initial, in the manner of a spoken language set down by ear, and it ends inside an Arabic formula.
Which language, or whether it is a word game after all, is open.

## Remaining gaps

- lines 8-9, *adukelt*, *al-kharqata.*, *adirt* - blocker: no-key-material (not in the Berber and Arabic dictionaries opened; needs a Berberist)
- line 11, the short word before *yawi* - blocker: illegible (vav or final nun; the tail of another letter crosses it)

## Escalation

- [x] siblings: no other letter of this hand found in PGP (15 Nov 2026); ENA 4100.7a not compared
- [x] clear-pages: clear lines 1-7 and 12-16 read; they give the spelling of gh and of the emphatic d
- [n/a] known-keys: no cipher
- [x] print: PGP, Elbaum 2022; Berber grammars and glossaries of Nafusa, Siwa, Ghadames, Awjila, central Morocco; Chetrit and Beider on Jews and Berber
- [n/a] key-rebuild: no cipher
- [x] retry: lines 7b-10 read again on a cleaned image, 28 Dec 2026

Not reached: Brugnatelli 2011 again in full, Souag's thesis, Beguinot 1931, Mitchell on Zuwara; Goitein and Friedman not opened for Berber.
Worth asking: a Berberist, and the Princeton Geniza Project.
