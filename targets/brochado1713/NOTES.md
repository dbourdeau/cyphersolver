# brochado1713: José da Cunha Brochado to D. Luís da Cunha, London, 22 December 1713 (Carta 134)

Status: read in part, with open avenues (bar of 40% of 1 Jan 2027). 11 of 15 enciphered words come straight from the key's first values (73%); four words need
a second value of a sign or a correction (*ceder*, *do*, *seu*, *tallento*). Recounted after review (31 Dec 2026): the
first count (14 of 15) took second values as read, which the README does not allow.
Method: key recovered based on plaintext from external sources (the "Decifrada" pairs in the same volume's appendix
and the deciphered copy of Carta 123), applied to a passage the volume leaves undeciphered.
Found in the Torre do Tombo sweep (Gemini, 30 Dec 2026); new to the repository (issues, catalogue, leads, research and
sweep records searched for the shelfmark and the DigitArq id, 30 Dec 2026; only research/torre_do_tombo/hits.jsonl
names the volume). Not the 1701 Paris ciphers of brochado1701a/b.

Torre do Tombo, Manuscritos da Livraria 638, PT/TT/MSLIV/0638,
[DigitArq](https://digitarq.arquivos.pt/documentDetails/7049343e7af44ba7b4ec18e74e1b2cd7): an 18th-century copy of
Brochado's letters from London (1712-1713) to D. Luís da Cunha, plenipotentiary at Utrecht. Cipher passages stand in the
text as dotted groups of numbers and letters. The appendix (images m0279-m0296, "Cartas em cifra ... decifradas")
gives cipher and "Decifrada" for 38 passages of 27 letters (`appendix_pairs.tsv`), and the clear text of Carta 123; Carta 134 (images m0275-m0277, signed "Londres 22 de
Dezembro 1713") is not among them. The scans are linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [values](decryption.txt) · [Portuguese](reading.md) ·
[English](translation.md) · [check](verify.py)

## What it says
Brochado writes that the Lord Treasurer (Robert Harley, Earl of Oxford) is busy with his new treaty, and, in cipher, that
"this rogue" may have meant to delay the Portuguese peace to make Portugal give way; that is impossible, he says, and
"only serves as proof of his talent". In the appendix pairs the same writer calls the Treasurer "Velhaco do Thezoureiro"
(Carta 79), so the rogue is Oxford. Portugal's peace with Spain, negotiated at Utrecht, was signed in February 1715.

## The cipher
Key 2 of the volume (Cartas 28-134): letters for letters, homophonic. Numbers 2-55 and the letter signs a c d e f m r x
y z, plus two compound signs, ff (s) and tt (l or ll). Groups are dotted signs, ended by a comma or semicolon; a group may
hold two short words (y.m.25.4.f.17 = a nossa). key.tsv gives every sign with its evidence.

The key was rebuilt by aligning the appendix pairs with their Decifradas (Claude, from Gemini's transcription, spot-checked
against the scans), then completed from the cipher copy of Carta 123 (images m0253-m0254) against its Decifrada (images
m0294-m0296): 11 = p, 25 = o, r = z (Paz), ff = s (desejão). Four values used here were checked by Claude on the scans:
- tt = ll: Carta 93 "m.a.z.tt.q.e.19.14.5.22.y" = intelligencia (image m0290, with its Decifrada); a single crossed t
  is l in "55.19.20.t.15.f" = Pellos (m0291).
- e = u/v as well as g: Carta 123 "13.e.y.m.x.d" = quando, "m.15.e.25" = novo (m0253; Decifrada m0294-0295).
- 20 = d once: Carta 79 "26.24.20.10.17.5.15 20.15" = "Velhaco do" (m0287, with its Decifrada); elsewhere 20 = l.
- d = o: 36 of 37 uses in the volume (Gemini's count, wave J); never e.

## Test
`python verify.py` decodes each group with the first value of every sign in key.tsv and checks it against the word of
the reading: 11 of 15 words read; three more need a second value (reported as such) and one a correction.
The passage is short, so the statistical validation cannot run (`_validate.py --na`); the evidence is that every
value used has its own deciphered occurrence elsewhere in the volume (key.tsv).

## Transcription doubts
Settled by William L. L. Williams V on two check sheets (31 Dec 2026), each sign enlarged next to known signs:
- `11.y.r` (paz), last sign - read: r, the same sign as the z of Paz in Carta 123; checked: image (sheet 1), decode
- `5.z.x.d.12` (ceder?), 4th sign - read: d (the o-sign); checked: image (sheet 1), decode; left as a hole
Read by Claude at zoom: `20.25.f.24.e` first sign is 20, not 2; `3.17.20.tt.19.m.a.d` has the double-crossed tt sign,
the same as in intelligencia (m0290).

## Limits
- Read by Claude with one reader's check sheets; not blind (the context of the letter was known).
- *do* rests on one occurrence of 20 = d (Carta 79); *seu* on e = u (11 occurrences); *tallento* on tt = l, which the
  double sign has nowhere else (it is ll in intelligencia; the single crossed t is l).

## Holes (4 of 15 enciphered words)
- *ceder*? `5.z.x.d.12`: the key gives c-e-d-o-r. The d-sign is o in all 36 other places in the volume, so the writer or
  copyist probably slipped; counted as a hole.
- *do seu* `20.25.f.24.e`: first values give l-o s-e-g; *do* needs 20 = d (once, Carta 79), *seu* needs e = u
  (11 times, Carta 123 and others). Second values, so two holes.
- *tallento* `3.17.20.tt.19.m.a.d`: tt = ll gives talllento; read with tt = l (second value), so a hole.

## Remaining gaps
- *ceder* (`5.z.x.d.12`) - blocker: workable; the key gives "cedor"; another copy of the letter would settle it
- *do seu* (`20.25.f.24.e`) - blocker: workable; second values 20 = d and e = u; another copy, or more Key 2 text, would settle it
- *tallento* (`3.17.20.tt.19.m.a.d`) - blocker: workable; tt read as l, a second value

## Escalation
- [x] siblings - the appendix pairs and the cipher copy of Carta 123 in the same volume
- [x] clear-pages - the clear text around the passage (images m0275-m0277)
- [x] known-keys - Key 2 of the same volume, rebuilt from the appendix
- [x] print - see Prior art: editions exist, none with text online
- [x] key-rebuild - every sign used has its evidence in key.tsv
- [ ] retry - the three groups above (four words)

## Prior art
Not cleared. Brochado's letters to D. Luís da Cunha were partly printed in O Investigador Portuguez em Inglaterra
(1811-1819); a selection, Cartas, ed. António Álvaro Dória (Lisbon, Sá da Costa, 1944); and an edition of 92
unpublished letters from a Braga (Biblioteca Pública) manuscript. Other manuscript copies: BL Add MS 20819 and the
Academia das Ciências de Lisboa (Série Azul). None has its text online (web search, 31 Dec 2026), so whether any prints
this passage deciphered is not known.

## Open avenues
1. Check the 1944 Dória selection and the Braga edition for Carta 134 (a library visit).
2. Compare BL Add MS 20819 or the Academia copy: another copy would show whether the copyist slipped in `5.z.x.d.12`.
3. Every other cipher passage of this volume has its Decifrada (Gemini's full sweep, 30 Dec 2026); the four manuscript
   volumes of Brochado's letters at the Biblioteca Pública Municipal do Porto may hold more Key 2 passages.

## Appendix pairs (added 31 Dec 2026, as asked in the review of #5645)

`appendix_pairs.tsv` lists the 38 cipher passages of the appendix (m0280–m0294) with the clerk's "Decifrada" under each: Carta, image,
cipher as written, Decifrada as written, and who checked it. All 38 were checked on the full-width scans (31 Dec 2026); m0295–m0296 are clear text only.
- A first copy by another model (Gemini) was corrected in about 25 places, mostly "f" written for "ff" and single numbers (Carta 13 sign 2 is 4;
  Carta 70 has 310; Carta 79 has 55.24). The page reads Carta 30 and Carta 58 where the first copy had 36 and 52.
- Carta 74: single f and the long ff-like stroke are hard to tell apart; marked in the table.
- Use: known plaintext for key.tsv, and a test of it. Run over the 22 pairs of m0287–m0294, the key gives most of each Decifrada. It differs where a sign has no
  value yet, where the clerk changed the wording, and in some single letters. The pairs suggest values for 28 (di), 107/108 (Rainha), 552 (Thesoureiro), 596 (Enviado), 521 (Hollanda). These are not yet in key.tsv.
- The pairs give no second case of 20 = d (only Carta 79) and none of the double-crossed tt as a single l (its one case is *intelligencia*, ll),
  so the count of 11 of 15 words stays (review, 1 Jan 2027; the scans were not opened).
