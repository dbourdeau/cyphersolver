<!-- Reading of the cipher of BnF fr. 3986 f. 168 (Nevers to Pisany, 14 Oct 1593, register copy), 29 Nov 2026, Brice Dudout
(with Claude). Built from ct_3986_f168_r3.txt (Daniel's ct_3986_f168_r2.txt with the blind shape plate of 28 Nov 2026
applied) decoded with key no. 46 unchanged (../key46.txt, ../decode46.py): decryption_f168_r3.txt. It follows Daniel's
texts/f168_reading.md and changes it only where the plate does.
Marks: [x] = letter or word supplied (a hole); [?x] = guessed word (a hole); [...] = unread, one word unless a number is
given; x{+y} = one-digit slip counted under the 14 Nov 2026 rule (24 for 34 = a, seen on the image in Daniel's re-read of
22 Oct 2026). Spelling as the key gives it; apostrophes and punctuation added. Clear words in ⟨ ⟩.
Word-by-word classes: count_words_2911.tsv. -->

# Nevers to Pisany, 14 October 1593 (BnF fr. 3986 f. 168, copy): the cipher

⟨... ce qu'il en dit et⟩ [le Duc de Nevers] ne sera receu come [Ambassadeur] pour pluseurs resons.

Je luy ay demande come [...] le Pape voloit que j'y alase; el[le] m'a dit n'avoir autre ch{+a}rge, ne me declarans que
j'y {+a}le [ou] non.

Je me sui[s] content[é] [...] de cela, et luy {+a}y faict pl[a]inte de lettre qu'il m'est [...].

[...] faict ale[...] pluseurs resons, et [...] pour en parler [...] vous a [le Cardinal Gondi] [le Duc de Mantoue] avec,
de m'avenser de plus pour faire ce que m'a esté escrit, qui est conforme au nostre.

Ce qu'il faict tenir segret, et le [faire] savoir a [Cardinal Gondi], a Gondi.

⟨... fait aussi qu'il⟩ [... 3] [?iules]

S'est nostre [...]; est bruit [?retour] segrete, tout yra [...].

## English

[The Duke of Nevers] will not be received as [Ambassador], for several reasons.

I asked him how [...] the Pope wished me to go there; she [His Holiness] told me she had no other charge, not declaring
to me whether I should go or not.

I was content[ed] [...] with that, and I complained to him of a letter that he [...] me [...].

[...] made [...] several reasons, and [...] to speak of it [...] you [...] [Cardinal Gondi] [the Duke of Mantua] with,
to go further, to do what was written to me, which agrees with ours.

Which he keeps secret, and to let [Cardinal Gondi], at Gondi, know of it.

(... also makes that he) [... 3] [?Jules]

It is our [...]; there is talk [...] secret, all will go [...].

## What changed (blind shape plate nevers1593-2811, Brice Dudout, 28 Nov 2026, 3/3 controls)

- Line 7, T4: the figure after 5 in `74 80 40 26 5? 54 63 1` is a 7: `57` = n, so *a Gondi* (a, null 80, g o n d i, null 1).
  Before: *a Go[51]di*, a hole. The sign 70̈ (Cardinal Gondi) comes just before; the spelled name after it may be the
  clerk's gloss of the sign or a second mention; we leave the sentence as the key gives it.
- Line 2, T1: the lone figure after 82̄ is a 7 with a bar, 7̄ = *quelque*. `82̄ 7̄ 69 2` = come quelque e [2] gives no word
  (the sense wants "comment" or "comme quoi"), so it stays `[...]`.
- Line 3, T2: the second figure of 27̄ is a 7, as written. 27̄ is *on*; the sense wants 29̄ *ou*. The copyist's slip is
  confirmed; it is a whole-word group, so *[ou]* stays a hole and the transcription keeps 27̄.
- Line 5, T3: the second figure of "10" is a 0. 10 (plain: *renvoie*) stays unread.

## Count (cipher words only; README "Only sure words count as read", 19 Nov 2026)

109 cipher words: 90 sure (82.6%), 19 holes. Before the plate: 89 sure (81.7%), with the same rules. Below 95%, so not
read. Lines 1-3 and 6-7 build sentences; lines 4-5, the short line and the last line keep holes. We count it **read in
part**; Daniel's class "decoded, not read" (22 Oct 2026) is his call, and we do not change it.

One place to check on a later plate: line 7 `6 82̄` in `ct_3986_f168_r2.txt`, where `texts/f168_corrections.tsv` and
`texts/f168_reading.md` give `68̄` *faire*. The r3 file keeps `6 82̄`, so *[faire]* is counted as a hole.
