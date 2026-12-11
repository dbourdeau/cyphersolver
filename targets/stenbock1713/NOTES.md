# Magnus Stenbock (prisoner in Copenhagen) and Peter Malmberg, cipher correspondence 1713-1717 (catalogue 455)

Status: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked) (unblocked 27 Oct 2026: Erlund's 1732 manuscript with the key and decipherments is online, Riksarkivet R0000422, per Brice Dudout)

Attempted 26 Oct 2026. No ciphertext could be reached online, so nothing has been transcribed or read. This session
located the letters, which the catalogue entry had not done. It also found that the cipher was broken at the time by
the Danish post office. The Danish decipherments are the likeliest source of an existing reading.

## The documents and where they are

- **Key.** Riksarkivet, Peter Malmbergs (Palmcreutz) arkiv, SE/RA/720725/~/E 4698 (record rpJEfXEhiqkAx4ZNqQe7c0).
  The note reads "chiffernycket mellan Magnus Stenbock och Malmberg för brevväxling under Stenbocks fångenskap (brev från
  denna brevväxling finns i Ericsbergsarkivets autografsamling)". The open-data API shows a physical instantiation only,
  with no IIIF manifest, so the volume is **not digitised**. The sok.riksarkivet.se page sits behind an ALTCHA captcha.
  The metadata came from data.riksarkivet.se.
- **Letters.** The Ericsberg autograph volume for Stenbock M-W (SE/RA/720266/01/Vol. 1-245/205, IIIF manifest
  `https://lbiiif.riksarkivet.se/arkis!A0040286/manifest`, 477 images) is digitised. It contains no cipher letters.
  Its image 68 is a cross-reference sheet ("Hänvisningsblad"): *Magnus Stenbocks brevväxling med Peter Malmberg under
  fångenskapen m.fl. handlingar, se: Vol. 52 "Magnus Stenbocks papper"*. That is Ericsbergsarkivet, Familjen
  Stenbocks papper, Magnus Stenbock d.ä.:s arkiv, **SE/RA/720266/02/02/005/52** ("Handlingar och brev, personalia
  rörande Magnus Stenbock d.ä."). Its neighbour, **005/50**, is "Handlingar rörande fångenskapstiden". Neither volume
  is digitised.
  - All 477 thumbnails of vol. 205 were scanned by eye on contact sheets. They hold letters of 1690-1712 and family
    letters of the 1760s. Images 72-75 are a child's letter dated 1768. None of the letters is in cipher.
- **Riksarkivet in Lund.** SE/LLA/30139/-/1, "Inkomna skrivelser till Peter Malmberg från Magnus Stenbock", is the
  Scanian governorship correspondence of about 1708-1710. It is not digitised. The 1712-1713 letters to Malmberg are
  printed in Naumann's edition (see below). They predate the captivity.

## The cipher was broken at the time, in Copenhagen

Christian Christoffer Erlund of the Danish post office was set to watch Stenbock's mail in 1714, while Stenbock was held
in Kastellet. Erlund broke the cipher of the letters to Malmberg and so learned of an escape plan. According to
enigma.dk ("Postspionen", Post & Tele Museum), the letters were written "i karakterer (chifre)". The system was a simple
substitution, with symbols standing for plaintext letters. Erlund was not trained in decipherment. He guessed one
correspondent's name, Aron Goldziher, in an enciphered signature and worked out the rest of the alphabet from it. He
also forged Stenbock's hand and added text of his own before sending letters on. Frederick IV's propagandists printed
extracts of Stenbock's captivity letters in German and French pamphlets (Populär Historia 1/2009). The cover name
"Abraham Budde" was used for Stenbock in the intercepted Hamburg mail (enigma.dk, "Brudte segl 1").

So the expected system is a simple symbol substitution, and the Danish copies or decipherments probably still exist.
That makes this likely an "existing decipherment" case once the letters are in hand.

## Ruled out on the Danish side

Rigsarkivet (Copenhagen), Krigskancelliet, Kommissionen vedr. Magnus Stenbock, "Ekstrakt A" (Arkivalieronline
epid 21658773, 207 images; image API `https://api.rigsarkivet.dk/ao/v1/images/75496591`-`75496797`). The title reads
*Extract A über des Grafen Stenbocks intercipirte Brieffe und Schrifften so im Futter gewesen*. Its table of contents
(images 2-3) shows that it summarises Stenbock's field archive, seized at Tönning in 1713. The archive is in 45
packets, including no. 27 "Correspondence mit dem General Kriegs Commissaire Mallemberg" and no. 45 Malmberg letters
received at Flensburg. These are 1712-13 campaign papers in German summary, not the captivity cipher letters.

## Prior art

- E. Naumann, "Magnus Stenbocks brev 1712-1713 till generalkrigskommissarien Peter Malmberg", *Karolinska förbundets
  årsbok* 1923, pp. 243-268 (21 letters). These are before the captivity and probably in clear. Not checked for cipher.
- O. Malmström, *Magnus Stenbock i fångenskapen* (1901). This is the standard study of the captivity and the likeliest
  place for a printed or quoted decipherment. Not seen online.
- S. Loenbom, *Magni Stenbocks lefwerne* 1-4 (1757-65), and *Bidrag til den store nordiske krigs historie* 2-5
  (Generalstaben, 1903-15). Not checked.
- Erlund's own memorial of 1719 and his papers at Rigsarkivet (Copenhagen). Not located at series level.
- DECODE R4101 (KB, Stenbock autograph 1713, decrypted) is a different item, as the catalogue says. It was not re-opened.

## Brice Dudout's report (email of 27 Oct 2026)

Not blocked after all, he reports. **Erlund's 1732 manuscript is in the Riksarkivet: SE/RA/760004/42, IIIF
R0000422, public domain.** It holds the key (Lit. F) and interlinear decipherments of the intercepted Stenbock-Malmberg
letters, the escape contract among them. Stenbock's own enciphered petition to Charles XII (pp. 697-707) is in a
different code that Erlund only partly glossed. Dudout has rebuilt it and read about forty passages Erlund left as dots,
but only about a third of the values are certain so far. Not yet checked here. Next: fetch R0000422 through the
Riksarkivet IIIF, transcribe Lit. F and one glossed letter, and compare with Dudout once he publishes.

## The petition's code is the code of Stenbock's letters to Ulrika Eleonora (11 Dec 2026)

Viktor Kvant's key for Stenbock's 1714 letters to Princess Ulrika Eleonora (Riksarkivet K 255, A0073659), which carry a
period interlinear decipherment, agrees with 34 of the 45 sure one-word values of Brice Dudout's petition reading that it
shares (the rest are spellings or EM values of that key): the petition is in the same code. See `targets/stenbock1714`
(`replay/replay.out`). That key may raise the petition's share of sure groups; nothing in `dudout/` was changed.

## Remaining gaps

- The whole correspondence. The originals (key E 4698, Ericsberg Stenbock vol. 52, perhaps vol. 50) are still not
  digitised, but Erlund's 1732 manuscript (R0000422) has the key and decipherments (Dudout, above): no longer blocked.

## Escalation

1. Siblings: searched the digitised Ericsberg autograph volume 205 page by page. It holds no cipher letters, but it
   points to vol. 52.
2. Clear pages / decipherments: the Danish Ekstrakt A was checked and is the wrong period. Erlund's decipherments are
   not located.
3. Known key: E 4698 exists but is not online.
4. Print: Malmström 1901 and the Danish pamphlets of 1714-16 are the next places to check. Neither was found online
   in this session.
5. Next moves, in order: (a) ask Riksarkivet for scans of E 4698 and Ericsberg Familjen Stenbocks papper 005/50 and
   005/52; (b) find Malmström 1901 (LIBRIS; possibly on runeberg or archive.org) and read its source notes for cipher
   letters and Danish decipherments; (c) search Rigsarkivet Daisy for Erlund and for the 1714-17 Stenbock
   interceptions (Gehejmearkivet / Tyske Kancelli).

## Brice Dudout, 15 Nov 2026 (revised 3 Dec 2026): Lit. L verified, petition to Charles XII decoded, not read

See `dudout/README.md`. Erlund's key (Lit. F) transcribed and checked on Lit. L (62/63 clear signs agree with his period
decipherment: verification, not a new reading; files in `dudout/evidence/litL/`). Stenbock's petition to Charles XII
([1 May] 1714, Erlund pp. 697-707), in a different one-part code that Erlund glossed only in part, rebuilt: decoded, not read.
Sure first: 720 of 1,192 groups (60.4%) in v2 of 3 Dec 2026 (714, 59.9%, in the C04 reading of 15 Nov). Sure + probable:
1,087 of 1,192 (91.2%), 943 of 1,014 outside the held-out page (93.0%); most of the gain is probable and rests on an
independent reading by Fable (Anthropic API), not checked by a person (`dudout/petition_reading_v2.md`). The files behind
the held-out p. 705 test, the Malmström crib and the Lit. L check are in `dudout/evidence/`. Malmström (1901) quotes about
12% of the petition from the Danish copy; a complete Danish decipherment probably exists in Copenhagen, not seen. Write-up:
https://bdudout.github.io/europe-chiffree/en/copenhague-1714.html

### Maintainer review, round 5 (3 Dec 2026, PR #645)

Both open points of our 15/19 Nov review are answered: the petition is stated as decoded, not read, sure first, and the
files behind the held-out p. 705 test, the Malmström crib and the Lit. L check are filed in `dudout/evidence/` (all 26
lines of `evidence/SHA256SUMS` and the 6 of `PREREG-FABLE-LOT5.sha256` check; frozen on the contributor's machine only,
so "by his record"). Recounted from `petition_groups.tsv`: 720 S, 367 P, 19 R, 86 U of 1,192 groups, as stated. Fable's
proposals enter as probable; the three S rows that cite Fable outside p. 705 also rest on Erlund's gloss. One reservation:
on the held-out p. 705, 8 groups (705.4 skadelig, 705.14 [und]sätt[ie]s, 705.15 berättat) went from probable or
unresolved in C04 to sure in v2 on the values of Fable's second proposal, with Erlund's gloss as before. We count them
probable: 712 of 1,192 sure (59.7%), the figure in `profile.json`. The class does not change. Lit. L is filed as "read
from existing decipherment" (verification) and the petition as "key recovered based on adjacent plaintext", partial
(`outcome.parts`). The scripts were checked by reading and by their committed outputs, not re-run here.
