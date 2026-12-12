# Proposal: two new DECODE records (draft, not sent)

Status: draft of 5 Nov 2026. Nothing has been sent or uploaded. To: George Lasry and Beáta Megyesi (DECODE), from Dan
Bourdeau. Write access is still pending (decode_updates/PLAN.md, "Still to decide"), so this asks first whether DECODE
wants these as records, and in what form.

---

Subject: Two historical ciphers not on DECODE, with transcriptions and keys: would you add them as records?

Dear George, dear Beáta,

While working through the catalogue I transcribed two cipher texts that have no DECODE record. I would like to offer
them as new records, if you consider them in scope, rather than edit anything on my own account. Both transcriptions
come from public images; I would send text only and no image files.

**1. Ramón de Cardona, viceroy of Naples, to Charles I, 1517-1520 (Madrid, BNE, MSS/20210/11/1-4)**
- Four signed Spanish letters. Letter 1 (5 Oct 1517 as dated on the page; the BNE record gives 5 Mar) has three
  cipher blocks, letter 4 (18 Jun 1520) one; letters 2 and 3 are wholly in clear. No decipherment or key is written on
  any leaf, and I found no edition or study.
- Images: BNE Digital, https://bnedigital.bne.es/bd/es/card?oid=0000173169 (public domain).
- What I have: a sign-by-sign transcription of the four cipher blocks, and a key recovered from the ciphertext alone
  (no crib). Two historical names confirm it (Borghese Petrucci, 1517; Giampaolo Baglioni, beheaded June 1520). About 75%
  of the plaintext letters read as sense and about half the sentences have no hole, so I would call it
  **Partially decrypted**, not Decrypted. 22 code types still have no value and 12 are doubtful.
- Related, not compared: BRAH 9/15 ff. 1-6 (your R9815-R9820, Galende Díaz 1994), a candidate key family whose
  images need an account with access.
- Files: `targets/cardona1517/transcription/` (four files), `key/key.tsv`, `decryption/decode.txt`. Write-up and
  data: https://github.com/dbourdeau/cyphersolver (`targets/cardona1517/`; PR 264 by Michael Brackx, who recovered the
  key and is credited in the profile).

**2. Pierre Des Noyers to Ismaël Boulliau, note in cipher, Danzig, December 1659 (Paris, BnF, Français 13020 f. 297)**
- A short numerical-nomenclator note (24 groups, 12 words) with a contemporary interlinear gloss above every group, so
  it was deciphered at the time. It is not in the printed edition of the letters (Berlin, 1859). Image: Gallica view
  608 of btv1b9061314b; I would link it and not copy it, as BnF reuse terms apply.
- What I have: the transcription of cipher and gloss, checked group by group, and the 00-99 nomenclator with
  superscript marks rebuilt from the twelve glossed passages of the volume (88.8% consistent). This is not the 1656 sign
  key of f. 315. Proposed status **Decrypted** (existing decipherment).
- Files: `targets/desnoyers1659/` (`transcription.txt`, `decryption.txt`, `key.tsv`, `translation.md`). Contributed by
  Brice Dudout, PR 263.
- Caveat: I have not yet settled whether the key should be labelled "reconstructed" or "from adjacent plaintext", and
  the English reading is still marginal on our own check. I would hold this record until that is resolved.

**Questions**
1. Do you accept records for material that is not already in your collection, and with which fields (Symbol Set,
   Cipher Type, languages) should I fill in?
2. Should the key be a separate DECODE key record, or a file attached to the text record?
3. Is "Updated by Dan Bourdeau, 2026 ... Write-up: <link>" still the right form for the additional-information field?
4. Any objection to listing Michael Brackx and Brice Dudout as contributors in that field?

I will not upload anything until you answer.

With thanks,
Dan Bourdeau

---

## Notes for me before sending

- Check every number against `targets/cardona1517/NOTES.md` and `targets/desnoyers1659/NOTES.md` on the day.
- Drop the Des Noyers part if the key wording is still open; send Cardona alone.
- The write-ups do not exist yet (`/writeup cardona1517`, `/writeup desnoyers1659`), so the "Write-up" links in the
  additional-information field would be dead. Run them first, or say so in the email.
- Cardona 75% and "half the sentences without a hole" come from the NOTES outcome line (4 Nov 2026); `_check_reading`
  scored its reading.md 0.486, which is below the bar for a reading.
