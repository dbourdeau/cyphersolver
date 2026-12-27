# P.Oxy. I 90 (BL Pap. 761): the two lines under the receipt

Status: closed: not a cipher; read in print by N. Litinas, ZPE 227 (2023) 145-148

A Greek receipt for wheat paid into the public granary at Oxyrhynchus (Clarus, ex-agoranomus, 8 artabae 4 choenices,
179-180 AD; sitologos Diogenes signs). Below the signature are two lines in Greek letters that Grenfell and Hunt
(P.Oxy. I, 1898, p. 153) could not construe as Greek and called "possibly a cryptogram of some kind". Kenyon (P.Lond.
III, 1907) failed to read them. The Duke Databank text leaves them out; DCLP 63528 lists them as a writing exercise.

## The reading (Litinas 2023)

The article was bought by the user and read here on 27 Dec 2026. The PDF is licensed to one person and is not in the
repository; neither is Litinas's drawing of the handwriting.

    [σ]ημῖον (l. [σ]ημεῖον), ὅτε μετ' ἐμοῦ ἦσα (l. ἦσθα) παρ' ἅλων,
    [ἔτ]ιλλον ἕνεκα τῆς παιδίσκης

In English (ours): "Sign: when you were with me by the threshing floor, I was plucking because of the girl."

It is plain Greek: a token, a fact known only to two people, of the kind letters use to prove who is writing. The same
hand wrote the receipt and the note. How sure each part is, in Litinas's own terms:

| part | state |
|---|---|
| σημῖον ὅτε | read; the first letter is η, where the 1898 edition printed an unread trace and a dotted ι |
| μετ' ἐμοῦ ἦσα | read, the τ dotted; ησα as ἦσθα is "most probable" to him (he had also thought of ᾖσα, "I sang") |
| ἕνεκα τῆς παιδίσκης | read without difficulty; the scribe writes σ in a shape normally used for ε. παιδίσκη may be a girl, a young slave or a prostitute |
| παρ' ἅλων and [ἔτ]ιλλον | a suggestion: letters dotted, several alternatives given. The sense of τίλλω here is open (picking crops, feeling anxious, being idle, annoying someone) |

He says the article "remedies at least half" of the text. Why a granary official wrote a token under a receipt is
also open: he offers a private memorandum, or a sign for Clarus that a third person made the deposit.

## Why it was not read here

The printed letters were wrong. Line 2 ends ενεκατηςπαιδισκης on the papyrus, printed as ετηεκατηεπαιδιετους in 1898.
Our decoder could not give the line from the 1898 letters. The same decoder of the second attempt, trained without
the token texts, reads ἕνεκα τῆς παιδίσκης at once from Litinas's letters (1.25 per letter, against 2.27 for the same
stretch as printed in 1898; `token_test/corrected.txt`).

The second attempt had proposed σημεῖον ὅτε ("possible") and μετ' ἐμοῦ ἦσθα ("conjecture", with τ for the printed ι,
and P.Lond. III 897 for ησα) before the article was seen. Litinas reads the same words and cites the same papyrus. This
is not an independent discovery: his reading was published in 2023, and the proposal started from a published summary
of his article. The order is shown only by the working session, not by a commit. It also had παρά
as a conjecture, which fits his παρ' (itself a suggestion). It had nothing for λαω or for line 2.

Litinas's title was already in our notes of 9 Nov 2026, from his CV. Brice Dudout's issue #1030 (28 Nov 2026)
identified it as an edition of these lines.

## Text (Grenfell-Hunt edition image, `lines.png`)

    [.] . ιμιονοτεμειεμουησαπαραλαω
    [. .]ιμονετηεκατηεπαιδιετους.

`lines.txt` holds the 48 letters outside the lacunae. The archive.org OCR of vol. I reads line 1 as
`plovoreperepouncamapadaw`: wrong; use the image. The papyrus itself was not reached (BL viewer and
`bl.digirati.io` manifest for ark `vdc_100147463086` refuse; HGV 20749 links them).

## First attempt, 9 Nov 2026 (superseded)

- Not a substitution cipher. With a Greek bigram model (Homer, Xenophon; Perseus) the lines as written score
  -2.46 and -2.29 per bigram, against -3.43 for shuffled letters of line 1; all 24 Caesar shifts, Atbash and
  reversal score worse (best shift -3.7 / -4.0).
- They segment as Greek. Over a Homer + Xenophon word list with itacism collapsed, line 1 beats all 150 shuffled
  controls and line 2 beats 149 of 150. Best segmentations, unchecked and not sense yet:
  line 1 ἡμείων ὅτε μὴ ἐμοὶ ἴσα παρὰ λαῷ; line 2 ἡμῶν ἔτι ἐκ ἄτη ἐπὲ διὰ τοὺς. The recurrent pieces
  (ἔτους at the end of line 2, παρα, ἐμου, ἔτη ἑκάστῃ ...) suggest Greek in phonetic spelling,
  not another language.

## Second attempt, 27 Dec 2026, before the article was seen

**Lead.** The Bibliographie Papyrologique entry for Litinas's article (BP 2023-0406; `Biblio/97/96731.xml` in
papyri/idp.data) summarises it: "Short note at the bottom of a metrema-receipt P. Oxy. I, 90 [...], interpreted as a
cryptogram or a writing exercise. Probably a clue to authenticate the message written on the papyrus." The article
itself was not seen, so whether Litinas reads the words, and how, is unknown. The hypothesis below was formed after
reading that summary and is not independent of it.

**Correction to the transcription notes.** On the edition image the dotted letters at the end of line 1 are
α λ α ω (the last four letters), not ρ λ α ω as the notes said before.

**Hypothesis.** Line 1 opens with the formula σημεῖον ὅτε, "sign: when ...", which papyrus letters use to prove
who is writing by a fact both parties know: [σ]..μῖον ὅτε, the lost letter, the unread trace and the dotted iota
being σ + η (or ει for η).

Parallels in the Duke Databank (read in its text files):

- SB V 7574: χαίρειν. σημεῖον ὅτε εἶπά σοι λυτρῶσαι τὸν καινὸν χιτῶνα.
- P.Cair.Zen. II 59192: σημεῖον δὲ ὅτι σοι ἀπέστειλα παρὰ Σώσου ἐρεβίνθου ...
- P.Euphrates 17: σημῖον ἔχις ὅτι ἐφάγαμεν λουκάνικα.
- P.Petaus 28 l. 18: ἄλλο σημῖόν σοι γράφω περὶ αὐτοῦ, ὅτε (databank: read ὅτι) ἡ γυνή σου ἐξελθοῦσα ... This one
  is a sign about a man, not about the writer.

**Tests** (`token_test/`; 64,048 texts, about 3.8 million words):

- The letters ιμιονοτε / ιμιονοτι, matched by sound and across word breaks, occur three times in the corpus: once
  with οτε (SB V 7574) and twice with οτι (SB V 8005; P.Petaus 28, σημῖον, ὅτι εἰς τὸν νῶτον ...). In all three the
  word is σημεῖον. This is the main internal evidence.
- Scores per letter (lower is better): line 1 2.45, line 2 2.16. Shuffles: none of 100 does as well for either line
  (best 2.67 and 2.60, medians 3.27 and 3.24). 60 held-out papyrus passages with misspellings and two hidden letters:
  0.54 to 2.26, median 1.52. Line 2 is inside the range of real misspelled Greek, near its worst end (55 of 60 score
  better). Line 1 is outside it, between the real passages and the shuffles.
- The first decoder run put σημεῖον ὅτε first with the two-letter gap, after a bug fix that made exactly this reading
  possible (a lost letter could not be the first half of ει; before it ἀρίθμιον came first). But its training texts
  included SB V 7574, the parallel itself, so that run is not independent evidence.
- Repeated with the five token texts left out of training: with the two-letter gap σημεῖον ranks first at one spelling
  cost, second (behind ἀρίθμιον) at another, and is not among the candidates at the third. Over all nine settings it
  is first in two. The decoder keeps σημεῖον in play and does not confirm it. ὅτε and ἐμοῦ return in nearly every setting.
- The decoder is a weak witness anyway: on the 60 real passages it gets 169 of 262 words (65%), and 9 whole passages.
- Line 2 changes with almost every setting (καὶ μόνη τῇ δεκάτῃ ..., δόκιμον ἔτη ..., χρόνον ἔτη ἑκάστης ...).

**Proposed reading of line 1, graded**

| letters | reading | grade |
|---|---|---|
| [.] . ι̣μιον οτε | σημεῖον ὅτε, "sign: when" (or ὅτι, "that": P.Petaus 28 l. 18 writes οτε where the databank corrects to ὅτι) | possible, the best candidate so far; σ and η are not visible, the sure letters are μιον οτε |
| μει εμου ησα | μετ' ἐμοῦ ἦσθα, "you were with me" | conjecture: needs τ for the ι of μει, which the edition prints as certain. ησα for ἦσθα is attested in O.Claud. I 170 (regularised so by its editors) and fits P.Lond. III 897 |
| παρα̣ | παρά, "at, with" | conjecture |
| λ̣α̣ω̣ | a name or place, or part of παραλά(β)ω | unread |

**Against it.** The parallels are letters or messages; this is a granary receipt. A writing exercise, the standing
alternative (BP 2023-0406; DCLP 63528, "writing exercise (or cryptogram?)"), is not excluded by any test here.

**Line 2: unread at that point.** [. .]ιμον could repeat σημεῖον (P.Petaus 28 gives a second sign) or begin with καί; nothing
decides it, and the rest gives no stable words.

**Harland's preprint** (figshare 28934249, 2025) calls the lines random gibberish, from letter frequencies, the absence
of doubled letters and unicity distance. The shuffle control speaks against a random order of the letters, not against
a writing exercise.

**Claims review, 27 Dec 2026.** A separate reader checked the page; it caught the training overlap, the overstated
"misspelled Greek" for line 1 and the omitted writing-exercise view. All three are corrected here and on the page.

## Remaining gaps

- παρ' ἅλων, [ἔτ]ιλλον and the sense of the verb - blocker: needs-physical-access; Litinas's reading is a suggestion
  and the British Library's images are "currently unavailable" (catalogue record 040-002105150)

## Escalation

- [x] print: Litinas, ZPE 227 (2023) 145-148, DOI 10.29091/2747-6448/227/025: holds the reading.
- [x] siblings, clear-pages, known-keys, key-rebuild: not needed; the text is not enciphered.
- [x] retry: the decoder reads Litinas's letters (`token_test/corrected.txt`).
