# supplgrec223: BnF Supplément grec 223, two riddles and a letter address in invented signs

Status: finished (key recovered from the clear text beside the cipher; write-up `docs/supplgrec223.html`)

Paris, BnF, Supplément grec 223 (Gallica `btv1b11005068p`, black-and-white microfilm scan), 16th century per the catalogue, paper, from Saint-Germain-des-Prés.
The volume holds rules for telling fortunes from the Gospel or Psalter, Manuel Philes on animals, an incomplete book on animals, prayers. The cipher is in two notes on the
end leaves, which the catalogue does not mention: the first front leaf, marked I (view 3, right page; "f. Ir" here), three lines; and f. 64v (view 72, left page), four lines.
F. Ir begins with remedies in ordinary Greek ("useful herb for ..."). F. 64v also has Arabic letters and figures, some with Greek names beside them, one row on the same line as B1.
The notes are not dated; the catalogue date is that of the volume. Found on 25 Dec 2026 by looking through opening and closing leaves in the sweep `research/sweep_2026-12-25_bnf_greek/`.

## Result

Simple substitution, spelled by sound: 197 signs, 25 kinds. The vowel is usually stacked above its consonant, or written inside it, as in Greek
abbreviation, so the text runs in syllables. Two signs stand for κ (one of them only for the word καί before a vowel), three for ς/σ, two for ι, one for στ.

1. **Riddle, headed "peri necron" (about the dead) in Latin letters.** "You beat me, teacher, and I ran away; and there where I ran I met a beast(?): it had five heads and four
   breaths. And if you find it out, beat me again." The heading gives the answer away: a dead man carried by four bearers (five heads, four that breathe).
2. **Riddle, half in cipher.** "Out of a white rock a man has come"; in Latin letters: "his form is like an angel's; at his voice the dead rise, and at his feet the earth
   shook". Small Greek above seems to have ἡλίου, "like the sun", instead of the angel; the word is corrected and doubtful. No answer is written. A cock hatched from an egg fits (white stone, crowing that wakes sleepers); that is our guess.
3. **Letter address** (f. 64v): "Most honourable and most noble among the archons, Sir So-and-so, and my beloved friend, and brother, greetings in the Lord." It is a
   model: ὁ δ(εῖνα), "so-and-so", stands where the name goes. The same opening is written in ordinary letters two lines above.

## How it was read

- The small Greek above line A3 reads εκ πετ τρας λευ κης ανηρ εξ ε λη: laid on the signs below, it gives ε κ π τ ρ α ς λ υ η ν ξ.
- With these, line 1 opened as "διδάσκαλε ... ἐκεῖ ὅπου ἔφυγα" and gave δ ι μ φ γ ο θ, and line 2 gave σ and χ (εἶχε).
- f. 64v then read "τιμιώτατε κ᾽ εὐγενέστατε ἐν ἄρχουσι": the words of the clear line above it, which had not been used for the key. This is the main check. Three signs (στ, a second ι, a second ς) occur once each, only on f. 64v, and take their values from their words there.

**Second transcription** (`blind_transcription.txt`): a separate AI agent of the same model family, given the images and a list of shapes under arbitrary letters, without values or
language. Counting the signs of each line, 193 of 197 are the same, eight of them with a mark of doubt. The four that differ are marked in Transcription doubts.

**Statistical test** (`docs/_validate.py`): pass. The key scores -2.68 per letter against -6.76 (sd 0.82) for random keys; keys refitted to six shuffled texts stay below it.

**Replay** (`docs/_replay.py`): 189 of 193 units exact, the other 4 marked; 27 of 39 words exact, 12 with a marked supply or emendation (mostly a final ν, ς or ρ that the writer left out).

## Earlier work

No mention of the cipher or the riddles in the BnF catalogue or Pinakes (diktyon 52993). No print of either riddle was found; the main collections (Milovanović 1986, Šangin,
Papadopoulos-Kerameus, Legrand, Politis) were not opened. Pinakes cites F. Filimon in *Savoirs prédictifs et techniques divinatoires* (2019), pp. 235-301, for the fortune-telling text on the
leaves that follow; it was not opened and may describe the first leaf. Parallels seen online: a Russian folk riddle of a funeral, "ten legs, ten arms, five heads, four souls"; an English
riddle, sent in without a source, of a male who came out of white stone, answer a rooster. The project's DECODE harvest has no record with this shelfmark.

## Remaining gaps

- end of line A1, the two or three signs between ὑ and τη - blocker: illegible; dark edge of the microfilm; ὑπάντησα is read from the traces and the sense.
- line A3, the end of ἐξελήλυθε - blocker: illegible; smudged and corrected by the writer; ἐξῆλθε is possible.

## Transcription doubts

- o (A1, after ρη) - read: ο; checked: image, decode, transcription; a tall loop runs into it; the second transcription saw a small ring with a stroke and gave no sign.
- v (A1, above ν) - read: υ; checked: image, decode, transcription; a cup shape; the second transcription has ο with a doubt.
- m, a (A1, before τη) - read: π, α; checked: image, decode, transcription; very faint; the second transcription has the crossed κ and π.
- c (A2, κεφαλας) - read: ς; checked: image, decode, transcription; two specks above a blot; the second transcription leaves it open.
- v (A2, ερευνησης) - read: υ; checked: image, decode, transcription; crossed by a long stroke.
- v, l, n, th (A3, end) - read: υ, λ, η, θ; checked: image, decode, transcription; smudged.
- l (B4, αδελφε) - read: λ; checked: image, decode, transcription; the second transcription takes it as an accent; then the writer left λ out.
- v (B3, ηγαπημενυ) - read: υ; checked: image, decode, transcription; ε expected; a slip or η by sound.

## Escalation

- [x] siblings: all 75 images of the volume seen as thumbnails; no other passage in these signs and no key.
- [x] clear-pages: the gloss, the lines in Latin letters and the clear copy on f. 64v used.
- [x] known-keys: not the numeral cipher; not the keys of Grec 1038, Grec 2228 or Coislin 126.
- [x] print: see Earlier work.
- [x] key-rebuild: every sign has a value.
- [x] retry: the dark line end read again with levelled contrast and the full key.
