# Tsarevna Sophia to Prince V. V. Golitsyn, two cipher letters, 1689 (Unsolved Catalogue no. 2582)

Status: no write-up (found already solved: deciphered without a key by N. G. Ustryalov and printed in his
*Istoriya tsarstvovaniya Petra Velikogo*, vol. 1, 1858, Prilozheniya X, with a facsimile of the first letter;
catalogue 2582 removed 9 Dec 2026; added here: the reading checked against the cipher plate word by word, the
cipher alphabet written out (Ustryalov printed none), and the two lines at the foot of Brückner's plate identified
as the opening of the second letter)

## Found already solved (9 Dec 2026)

- **The plate.** A. Brückner, *Illyustrirovannaya istoriya Petra Velikogo*, vol. 1 (1902), p. 91, plate "Два письма
  царевны Софьи къ князю В. В. Голицыну въ 1689 г." (archive.org `illjustrirovannajaistorijapetravelikogo43`,
  leaf n98, 1655 x 2600 px; the Wikimedia Commons GIF of the catalogue entry, 658 x 799, is a lower-resolution
  scan of the same plate). Brückner's text (p. 90) says only that two letters of Sophia's to Golitsyn survive,
  "full of tenderness", and cites Ustryalov.
- **Ustryalov 1858.** *История царствования Петра Великого*, vol. 1, *Господство царевны Софии* (St Petersburg,
  1858), Приложения X, pp. 382-384: "Письма царевны Софии Алексеевны цифрами князю Голицыну", both letters in
  full (archive.org `istorijatsarstvovanijapetravelikogot148`, djvu text lines 24510-24600). His note 55: the
  letters were copied "letter for letter" from the originals, which came into the State Archive from the office
  of the Kammerzahlmeister Morsochnikov; the wrapper carries a Petrine-era note "Письма старинныя царевны Софии;
  подал Григорий Писарев в 1718 году. А где сысканы, не объявлено"; "они писаны цифирною азбукою; первое из них
  прилагаю вполне в верном снимке (см. в конце книги). Ключа к ним нет, и мне стоило немалого труда их
  разобрать." So the key was recovered from the ciphertext by Ustryalov, and the first letter was published in
  facsimile at the end of his volume. Brückner's plate is very probably redrawn from that facsimile (not compared:
  Ustryalov's facsimile leaf was not looked for in the scan).
- **Later.** The 26 Nov 2026 Russia sweep (`research/sweep_2026-11-26_russia/README.md`) had already noted RGADA
  f. 5, op. 1, no. 181 ("cipher letters of Tsarevna Sophia Alekseyevna to V. V. Golitsyn") as read by others:
  S. N. Gladkovsky, archive.org item `Letters_914` (2012, six documents, one alphabet) and a decipherment in
  *Наука и жизнь* (1966). Neither was read for this check. The catalogue vetting of 14 Nov 2026 searched Brückner's
  text but not Ustryalov, and missed the sweep row.
- **Where the originals are.** Probably RGADA f. 5 (Correspondence of high persons), op. 1, no. 181, per the
  sweep; not verified.

## What was done here (9 Dec 2026)

1. Downloaded the Commons GIF and the archive.org leaf of Brückner p. 91; straightened (3 degrees) and cut
   zoomed line strips (`img/`, git-ignored).
2. The first words gave the system at once: "свѣ(т) мой братецъ васенка здравствуй батюшка мой на мно-": one
   sign per letter, words separated, superscript letters under titlo as in ordinary script. The opening was
   recognised from memory of the printed letter ("Свет мой, братец Васенька..."), so this is a crib from the
   published plaintext, not a ciphertext-only break; Ustryalov's text was then fetched and aligned.
3. Every word of letter 1, line by line on the plate, matched against Ustryalov's printed text, through
   "о Христѣ на вѣки неищетные. Аминь" and the signature line. No word of his text was found missing or out of
   place. `reading_letter1.txt` holds his text laid out on the plate's lines (494 letters, 106 words, measured).
4. The two lines below the signature are the **opening of Ustryalov's letter 2**: "Свѣтъ мой батюшка, надежда моя,
   здравствуй на многия лѣта" (47 letters). The plate carries nothing more of that letter.

## The cipher alphabet (from the plate)

Simple substitution of the Cyrillic alphabet by invented signs, many shaped like other cursive letters (the sign
for р is a т, for а an м, for о an 8). Words are separated; abbreviation and superscript letters follow normal
17th-century script (Бжиею, Гди, свѣ^т, брате^ц, тогда). Values settled from repeated words:

| letter | sign | | letter | sign |
|---|---|---|---|---|
| а | м-shaped (cursive м) | | н | large X |
| б | ⊥ with a curl (underlined stroke) | | о | 8 |
| в | two forms: reversed 6-curl, and ƅ (b with loop) | | п | P |
| г | open circle with a dot or stroke inside (⊍) | | р | T |
| д | N / Ӈ (н-shaped) | | с | ) |
| е, ѣ | E (one sign for both) | | т | + (cross, often f-like) |
| ж | circled 6 | | у | looped ℓ |
| з | ʒ (3-shaped) | | х | Z (also ∞ above the line) |
| и, й | φ-like loop on a stem | | ц | small н-shaped sign above the line |
| к | 7 | | ш, щ | underlined trident (Ψ) |
| л | E with a crossbar (Ξ) | | ы | ω |
| м | small looped x (ꭗ) | | ю | ᵲ / ⓦ-like sign |
| | | | я | c joined to + (ꞓ+) |

Not settled from the plate: the sign for ч (a crib place, "счастиемъ", is unclear on the plate), and whether
д and ц share one н-shaped sign or are two signs the 1902 redrawing makes alike. A few places on the plate are
ambiguous sign by sign (с drawn like 7 in "здравствуй" of line 3, an upright + for н in letter 2).

## Sign transcription and raw decryption (9 Dec 2026)

`transcription_letter1.txt` and `transcription_letter2_opening.txt` give the plate sign by sign in ASCII codes (legend
in each header): 456 signs in letter 1 (98 words, 22 of them with a sign not made out; 33 signs unread) and 42 in
the letter-2 opening (3 unread). `decrypt.py` applies `key.md` unchanged; its output is `decryption_*.txt`. The raw
decryption agrees with Ustryalov's text wherever the signs are clear. Where it differs it shows spellings he
normalised or the redrawn plate garbles: **аднакоже** (Ustryalov однакоже: the sign is the а-sign, clearly), пише
(пишешь), охрсте (о Христѣ), неиштны (неищетные), здравкт- for здравст- (line 3), та мтогия for на многия
(letter 2). Word gaps are transcribed as seen, so some words run together (итвои, амне, наего).

## Remaining gaps

- 33 signs of letter 1 and 3 of letter 2 not made out on the 1902 redrawn plate (blocker: illegible copy).
- Ustryalov's own facsimile and the originals (RGADA f. 5, op. 1, no. 181?) not compared. The last twelve leaves
  of the archive.org scan of his vol. 1 (n488-n499: contents, errata, endpapers) carry no facsimile, so the plate
  is bound elsewhere in that copy or missing from it. Reading the unread signs would need one of them (the
  originals: RGADA, not online).
- The second letter in cipher: only its first two lines are reproduced by Brückner; its full cipher text was
  not seen (Ustryalov printed only the deciphered text of letter 2).
- Gladkovsky 2012 and *Наука и жизнь* 1966 not read.

## Escalation

Nothing left to escalate for a reading: both letters were deciphered and printed in 1858. Settling the 36
unread signs would need Ustryalov's facsimile leaf (not at the end of the archive.org copy; another copy of vol. 1) or RGADA images.
