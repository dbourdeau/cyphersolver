# Sir Edward Stafford to [Walsingham], 9 November 1586 (BL Harley MS 1582 ff. 76-77; DECODE R8504)

DECODE refill catalogue entry for "Sr. Ed. Stafford to unknown recipient", 9 Nov 1586 (rule-scored class C).
Worked 22 Sept 2026.

Outcome: **read.** The letter is a short holograph in clear English (f. 76r, signed "E Stafford"; f. 77 blank
apart from show-through). The only cipher is one word of seven signs on line 2, which reads **princes** with
Stafford's Walsingham letter key rebuilt in `targets/harley1582r8500/` (same volume, same cipher).

## What the record is

DECODE R8504, 2 images: f. 76r text, f. 76v/77 blank. Opening (clear, read here): "Sr, I receaved as I was puttinge
penne to this paquet a paquet wth [cipher] from your honor sent into ...". The rest of the clear text (about ten
lines) is a courtesy/business note that is not needed for the cipher and is only roughly transcribed.
The recipient is not named on the page; "your honor" and the series (R8500-R8503, addressed to Walsingham) point
to Walsingham. DECODE "London" is the holding library, not the place of writing (Paris, Stafford's embassy).

## Reading

| ciphertext | key values (targets/harley1582r8500/key.tsv) | reading |
|---|---|---|
| E Π x h ρ 6 II | E=p, Π=r (context), x=i, h=n, ρ=c (context), 6=e, II=s | princes |

Five of seven signs take the sibling key's values directly (E, x, h, 6, II). Π (an r-form, not the O+ sign) and ρ
(rho, u in R8501's single occurrence) are read r and c from the word; no other English word fits p?in?es.
Measured: 7 tokens, 7 distinct.

## Prior art and print

CSP Foreign XXI pt 1, Nov 1586 1-15 (BHO pp. 123-146) calendars a different Stafford letter of 9 Nov (to Burghley,
SP 78/16 no. 74); this Harley letter is not calendared. No decipherment on the page.

## Verification 4, 23 Oct 2026

The texts entry was marked read but points at a one-word file (`plaintext.txt`: *princes*), which cannot be scored as
sentences. Relabelled **not prose** in `profile.json`, with a note: the letter is clear and its one cipher word is
deciphered. Class and fraction unchanged.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py harley1582r8504` apply the key rebuilt in
`targets/harley1582r8500/key.tsv` (one sign, one letter, the first value of a cell) to `ciphertext.txt` and compare it
with `plaintext.txt`. Five of the seven signs (E, x, h, 6, II) give p, i, n, e, s, all as read. Π and ρ are not in
key.tsv, so the key gives *p?in?es*; the r and c were read from the word and were not marked. Two brackets added to
`plaintext.txt` (*p[r]in[c]es*) with a header comment; no letter changed. Replay: reproduces (every difference marked).
The check is weak: one word, and two of its seven letters come from the word itself.

## Remaining gaps

None in the cipher. The clear text is only roughly transcribed (not cipher).

## Escalation

- [x] siblings: R8500-R8503 in the same volume; key from R8501 (f. 72r decipherment) and R8502 glosses
- [x] clear-pages: f. 77 blank; no decipherment
- [x] known-keys: harley1582r8500 key reads it
- [x] print: CSP Foreign XXI pt 1 November 1586 checked; not calendared
- [n/a] key-rebuild: single word, read with the existing key
- [x] retry: re-cropped the run at 8x and re-read sign by sign

Images: DECODE login, git-ignored (copies in `targets/harley1582r8500/sib/R8504_*`).
