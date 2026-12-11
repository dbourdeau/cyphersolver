# Kurtz to Michael Adolf von Althan, Buda, 8 October 1624: three cipher passages (regest 59173)

Filed 8 Dec 2026 from issue #1498 by Andreas Jäger (JaegerAndi), with Claude; maintainer review the same day (round 23).
Issue #1498 covers three letters of Johann Jakob Kurtz von Senftenau; this letter is in a **different cipher** from the
other two (simple substitution, not Kurtz's homophonic main system), so it has its own folder (one key, one entry). The
main-system letters of 23 Dec 1623 and 27 Apr 1624 are in `targets/kurtz1623/`, which also holds the contributor's
whole data archive (doi:10.5281/zenodo.24963079, CC BY 4.0; the TEI files of the edition and the facsimiles are left out).

Outcome: **key recovered from ciphertext-only**, class **read** (184 of 189 cipher words, 97.4%; 5 holes).

## The document

HHStA Wien, Staatenabteilungen, Türkei I, Kt. 109, Kv. 3, fol. 64r-65v: Kurtz to Count Michael Adolf von Althan, one
of the imperial commissioners, Buda (Ofen), 8 Oct 1624. Hungaricana regest 59173 ("without decipherment"); QhoD edition
o:kuse.l.hbg.16241008a (Stoyanova, Cziráki and Kurz, eds., 2024), which prints the three passages as `[chiffre]`. Four
images. A German letter in clear with three cipher passages (12, 3 and 10 manuscript lines). Same day, same matter: the
letter to the Emperor, o:kuse.l.hbg.16241008, in Kurtz's main cipher, with a chancery copy.

## The cipher and the key

Digits and drawn signs, 25 types on 1,035 signs (transcription x; 23 letter signs, a word sign and an abbreviation mark;
the 1,035 signs carry 1,031 letters), index of coincidence 0.072: one sign per letter, a simple substitution (`contributor_jaeger/key_system2.tsv`). Values from simulated annealing (12,000 steps, 40 restarts)
against a 6-gram character model of the clear text of the edition; three set from the sense in the reading: `30` = y
(both uses side by side: "sy bey", not "se bee"), `[NEU_CC]` a large word sign read as "ihr May." (twice), `[NEU_KUERZ]`
an abbreviation mark after "grosg" (twice; the clear text of the same letter has the same loop after "großg").

## Files

- `transcription_x.txt`: the CHIF lines of transcription x (from `contributor_jaeger/lanes/D_fehlend_x/abschrift.txt`).
  Transcription y is in `lanes/D_rest_y/`.
- `decryption.txt`: our unedited application of key_system2.tsv to x.
- `reading_de.md`: the contributor's reading (from `contributor_jaeger/lesefassung_16241008a.md`) with our marks.
- `translation_en.md`: his English translation.
- `replay.py`: key replay.

## Review, 8 Dec 2026

- **One key, one entry.** The issue sent this letter with the two main-system letters; it is split out here because its
  cipher is different.
- **Method: ciphertext-only.** No plaintext of these passages exists (no decipherment on the images or in the edition).
  The language model was built from the clear text of the whole edition with the cipher passages cut out. That corpus
  held the clear text of the same-day letter to the Emperor, which treats the same matter (it has "sehr perplex
  gemacht"); the contributor's control removed it and this letter from the corpus and capped each letter at four signs,
  and the solver returned the same key for 24 of 25 signs (99.9% of the text). His matched controls: three other letters
  of the edition re-enciphered with random keys of the same kind and removed from the model were recovered completely
  in the best run (27, 34 and 20 of 40 runs above 90%). The reading consulted the letter to the Emperor (for the missing
  negation); nothing was supplied from it. Not rerun here.
- **Blind?** The transcriptions were made blind (neutral sign list, no key, no decipherment); the key came from the
  solver, not fitted by hand to a known text, and there was no plaintext to fit it to. The reading step saw the edited
  clear text and was not blind. No held-out test applies: there is no reference text.
- **Replay.** `replay.py`: 1,031 of 1,033 valued signs give the reading's letters; three words are marked; no unmarked
  difference.
- **Count.** 189 cipher words (the word sign counted as one word). Holes: unbeg[r]undte and aufhaltun[g] (writer's slips
  seen on the image by the contributor's model: s and r overwritten; the h sign written for g), gle[i]chfals (i missing in
  the cipher), and the word sign twice. 184 of 189 = 97.4%: **read**. The contributor's own measure, which counts a word
  as sure only when both blind transcriptions give it unchanged, has 181 sure, 6 probable and 2 unresolved (95.8%).
- **Not in the cipher.** Passage 1 says the commissioners resolved "sich vor meiner entlassung in ainige tractation
  einzulassen"; the sense wants a negation, which is not in the cipher (neither "nit" nor "kh" before "ainige" on the
  image, per the contributor). The chancery copy of the letter to the Emperor has "kheinen anfang zue machen". The
  translation supplies [not]; the reading keeps the cipher as written.
- **Not checked here.** The images (gams.uni-graz.at refused by the review network on 8 Dec 2026); the identification of
  the word sign as "ihr May." beyond the sense. Statistical validation not run (corpus not cached).

## Prior art

The regest says "without decipherment"; the edition prints `[chiffre]`. Andrew Aymeloglu found the three catalogue 1227
items online in QhoD (issue #1101, 30 Nov 2026); the sweep of 7 Dec 2026 (`research/sweep_2026-12-07_500_qhod_kurtz/`)
noted the parallel letter to the Emperor. The AIS was not reachable for the contributor, so a decipherment filed elsewhere
in the HHStA is not excluded. Not on DECODE. Preprint: Jäger 2026, doi:10.5281/zenodo.24963079.

## Transcription doubts

Every place where x and y differ, every sign x marked doubtful (`?`) or gave with an alternative (`a|b`), and the signs
valued in the reading. "Image" is the contributor's model's check on the QhoD facsimile (his reading file says the
disputed signs were looked up on the images); "transcription" is the other blind run. Not re-checked on the image here.

- `[NEU_PI]|[NEU_Q_VOLL]` (passage 1, sign 23, end of l. 1, in unbeg-?-undte) - read: s (written), r intended; checked: image, decode, transcription; Π and the filled q written over each other, a writer's correction; only r gives a word; kept as s in the transcription, the word is a hole (unbeg[r]undte).
- `Lq` (passage 1, aufhaltun-?) - read: h; checked: image, decode, transcription; both runs read the q-shaped h sign, not the g sign; the clear text a little later has "aufhaltung"; writer's slip, hole (aufhaltun[g]).
- `30` (passage 1, twice, "sy bey") - read: y; checked: image, decode, transcription; both runs read 3 with an attached 0; the solver gave e ("se bee"); y gives "sy bey", Kurtz's spelling in clear.
- `[NEU_8]?` (passage 1, sign 185, in zu haben) - read: e; checked: image, decode, transcription; y agrees; "haben".
- `[NEU_PI]` / i (passage 1, "ob es") - read: s; checked: image, decode, transcription; y has another sign (ei); the s is clear on the image per the contributor; "es".
- `[NEU_CC]` (passage 1 after "ob es"; passage 3 after "von") - read: word sign, [?ihr May.]; checked: image, decode, transcription; x read e, y z; larger than the letter signs and no letter fits either place; value inferred, kept as a hole.
- `[NEU_3]|[C_REV]` (passage 1, sign 360, in hochvernunftig) - read: n; checked: image, decode, transcription; image only through the two blind runs: x saw n or g, y read n without doubt; only n gives "hochvernunftig".
- `t` after "di" (passage 1, "die") - read: die; checked: image, decode, transcription; y has "dite"; the extra stroke is the descender of the r of "hochvernunftig" in the line above.
- `[DREI_O]?` (passage 2, sign 29, in zweifle) - read: f; checked: image, decode, transcription; a sign blotted out and f written above it, both runs take the correction; "zweifle".
- `[C_REV]?` and `[NEU_3]|[C_REV]` (passage 2, grosg-, end of l. 1) - read: g; checked: image, decode, transcription; overwritten at the edge; "grosg." followed by the abbreviation loop `[NEU_KUERZ]`.
- `[NEU_KUERZ]` (passages 1 and 2, after grosg) - read: abbreviation mark, no letter; checked: image, decode, transcription; the solver gave e ("grosgeherrn"); the clear text of the letter has the same loop after "großg", expanded by the edition as "großgünstigen".
- `[NEU_PI]|[PI]` (passage 3, sign 126, in unrathsamb) - read: s; checked: image, decode; Π with a foot to the right, the size of [NEU_PI]; "unrathsamb".
- `[NEU_8]?` (passage 3, sign 212, gle-?-chfals) - read: e; checked: image, decode, transcription; the e is overwritten and no i sign follows; writer's slip, hole (gle[i]chfals).
- `[GATTER2]` with two strokes (passage 3, "wöllen") - read: ö; checked: image, decode, transcription; both runs note the two strokes; the sign is o in the key and the word reads either way; the umlaut is kept by the stated convention.
- `2|[NEU_3]` (passage 3, sign 246, in "ob sie") - read: b; checked: image, decode, transcription; image only through the two blind runs: x saw 2 or n, y read 2; the first alternative, 2 = b, gives "ob", n gives no word.
- `[NEU_20]` (passage 1, perplex) - read: x; checked: image, decode; once; the letter to the Emperor has "sehr perplex gemacht" in clear.

## Remaining gaps

- word sign [NEU_CC] (passages 1 and 3), read [?ihr May.] - blocker: too-short; two uses, no plaintext; the Emperor fits both places.
- unbeg[r]undte, aufhaltun[g], gle[i]chfals - blocker: no-key-material; writer's slips seen on the image; each corrected word counts as a hole under a key rebuilt here.

## Escalation

- [x] siblings: the same-day letter to the Emperor (main cipher, chancery copy) consulted for sense; the other Kurtz letters in QhoD use the main system (targets/kurtz1623).
- [x] clear-pages: the four images and the edition carry no plaintext of the passages.
- [x] known-keys: Kurtz's main key (12 Dec 1623 decipherment) does not apply: different sign set, one sign per letter.
- [x] print: QhoD edition and regest: [chiffre], without decipherment.
- [x] key-rebuild: annealing gave every letter sign; the three remaining values set from the sense.
- [x] retry: second transcription solved separately (4 of 1,036 letters differ); controls with and without the parallel letter.
