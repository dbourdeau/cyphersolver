# Faenza 1425: Averardo de' Medici and Piero Guicciardini to the Dieci di Balìa, 27 October 1425

Status: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked) (blocked: the ciphertext is not online; ASF photographs needed)

Session of 24 September 2026. Catalogue entry 337. Goal set by Daniel: decipher the letter that Rinaldo degli
Albizzi's embassy in Rome could not read.

## What is known

- **The letter.** Guasti, *Commissioni di Rinaldo degli Albizzi* II (1869), Commissione XLVII, pp. 457-458
  (archive.org `bub_gb_3ZkvD-9ug8IC`, djvu text l. 27950-28000; `guasti2.txt`, git-ignored). The Dieci forwarded
  to the embassy in Rome, with their letter of 30 October 1425, "quella de' vostri commissari da Faenza" and asked
  for it back ("Pel primo ci rimandate la lettera, quando l'avete adoperata"). Rinaldo's register copies it headed
  "Copia. Magnificis dominis Decem balie": the clear opening (the Lord of Faenza's news from the Governor of
  Bologna; Caldora and Antoniuccio dall'Aquila going over to the Duke of Milan; messer Sbardellato and the ransom
  of Perin Turco, with Niccolò da Tolentino), then breaks off at *"Quanto più pensiamo etc. quia multa sunt
  ciferata, nobis ignota. Sed infra, in fine: Faventie, 27 octobris 1425. Vestri servitores Averardus et Pierus"*.
  Guasti's note 2 names them: Averardo di Francesco de' Medici and Piero di Luigi Guicciardini.
- So the cipher part starts at "Quanto più pensiamo" and runs to the date; its length is unknown ("multa").
  The embassy did not have the commissioners' key. The original went back to the Dieci and should be in
  **ASF, Dieci di Balìa, Responsive**, the filza for October 1425.
- **No key known.** Gabbrielli's key volume (ASF *Alfabeti ... carteggio dei Dieci di Balìa*, 1863-64, Ilardi reel 58,
  Yale Dataverse doi:10.60600/YU/XKVOWE) has 1424 keys (pp. 1-4: Galeotto Fibindacci da Ricasoli twice, "Johannes",
  "Zaninus et Conradinus") and then 1430 keys (pp. 5-9, filza 8). Nothing for 1425-29. The filmed sender index
  covers only A-B, so whether Gabbrielli saw an Averardo cipher can't be checked from the film.
- **Candidate key found 6 Nov 2026 (untested).** ASF, Mediceo avanti il Principato LXXII 180 is a key sheet whose name
  list fits the Romagna war of 1424-25 (Agnolo della Pergola, Piccinino, Faenza, Forlì, Oriolo); LXXII 182 is "Cifra
  d'Averardo con Astore" (Lucca war, c. 1430). MAP images download by curl. See `research/sweep_2026-11_asf_florence/`
  (README, `keys.json`). The 1425 letter itself (Dieci di Balìa, Responsive) is still not online.
- **Likely family.** The 1424 commissioner cipher of Ricasoli (`targets/florence1429/`, key extended there) is the nearest
  known Dieci commissioner system in the Romagna. The Faenza letter of 1425 may use a related table. That can be
  tested only when the ciphertext is in hand.

## Where the letter is not (checked this session)

| source | result |
|---|---|
| DECODE, all Florence records (dump of 10,106 records + live list to R10198) | Florence holds only Dieci Responsive 2, 3, 7, 8, 9, 22 (R3753-R3789), R3752, R3796 and the later ASFi SII keys. None is from 1425. All 32 images of R3758-R3789 fetched (cookie) and viewed. Details in the table below. |
| Yale Dataverse (Ilardi microfilm) | Only reels 58, 207 and 1503 are online (as found for florence1414). |
| ASF PAD / MAP online images | `archiviodistatofirenze.cultura.gov.it` and all of `cultura.gov.it` time out from here and in the in-app browser (24 Sept 2026); the old `archiviodistato.firenze.it` host returns 410. On 23 Sept PAD held, of the Signori/Dieci fonds, only *Signori, Legazioni e commissarie* 1-28 (florence1414). The Dieci Responsive are not digitised. |
| Print | Guasti prints no decipherment. Web search (Treccani DBI on Piero Guicciardini, Averardo de' Medici) finds no edition or study of the cipher. |

### DECODE Dieci records R3758-R3789 as seen (for the DECODE queue)

| record | filza/no. | what it is |
|---|---|---|
| R3758, R3759, R3760, R3762 | 7/59, 61, 66, 70 (old nos. 55, 60, 5?, 68) | Letters of Filippo Maria Visconti ("Dux Mediolani etc. Papie Anglerieque comes ac Ianue dominus") in Latin, mostly cipher; R3758 signed "Conradinus", R3762 "Zaninus"; R3762 dated 1424. These are the 1424 Milanese letters of Gabbrielli's keys pp. 3-4 ("Johannes", "Zaninus et Conradinus", filza 7). |
| R3761 | 7/102 (old 100) | Alberico, count of Cunio and Lugo ("Albricus comes Cunii et Lugi comes"), to the Dieci, in Italian with cipher runs glossed interlinearly; dated "die xxi Iunii" 1422/1432 (digits unclear). |
| R3763 | 7/71 (old 69) | Italian letter with short cipher runs; unsigned at preview size. |
| R3764 | 8/82 (old 75) | Two pages, almost all cipher, signed "Servitor ... de Fibindaccis", "Ex Pontremulo, 4 martii 1430"; address "Magnificis et potentibus dominis Decem Balie". Gabbrielli's 1430 Fibindacci key. |
| R3765 | 8/111 (old 102) | 19th-c. clear sheet endorsed "Decifrato della lettera al n. 115": the decipherment of R3766. |
| R3766 | 8/127 (old 115) | Italian letter with long cipher passages, "al Guasto ... ad xxx d'agosto 1430". Read at the time via R3765. |
| R3767-R3770 | 8/128-131 (old 116-119) | Cipher slips and letters of 1430 in the same sign set as R3766 (R3770 dated 1430). |
| R3771-R3773 | 9/172-174 (old 161-163) | Averardo de' Medici to the Dieci, October 1431, **clear**, no cipher. |
| R3774-R3787 | 9/181-194 | Lorenzo Ridolfi and Lorenzo di Giovanni de' Medici, ambassadors (Rome), to the Dieci, 1431, **clear**; R3786 signed "Lorenzo Ridolfi K., Lorenzo de' Medici". No cipher seen at preview size. |
| R3788 | 22/243 | Cipher slip, graphic signs, no clear text. |
| R3789 | 22/244 | Niccolò Soderini to the Dieci, 16 [October], clear Italian, no cipher. |

## Where the siblings may be (lead for when ASF is back)

The 1955 inventory of the *Mediceo avanti il Principato* (archive.org, `map_inv1.txt`, git-ignored) lists
Averardo's incoming letters as commissioner at Faenza, July-December 1425: **MAP I** nos. 89-207 (among them
the Dieci, 28 July 1425, n. 89; Cosimo, 14, 18, 21, 27 and 30 October; Alamanno Salviati; Lionardo de' Bardi, the
Oriolo commissioner; Niccolò Fortebraccio; letters "ad Averardo e Piero Guicciardini, commissari a Faenza") and
**MAP II** nos. 1 and 375 (October 1425). MAP is fully digitised on the ASF site. The inventory marks no piece of
these as "in cifra", so they are probably clear. They could still hold a cipher passage, a key or a clear
draft of the 27 October letter. None of them has been seen.

## Remaining gaps

- The whole cipher part of the letter of 27 October 1425 (from "Quanto più pensiamo" to the date).
  Blocker: needs physical access. No image is online, and the original is in ASF Dieci di Balìa Responsive, 1425.

## Escalation

- Siblings: DECODE's Dieci records all checked (none of 1425). MAP I-II siblings listed but not viewable today
  (ASF servers down). Recheck them when ASF is back.
- Clear pages / crib: the clear opening printed by Guasti is known. Rinaldo's register has no cipher to test against.
- Known keys: Ricasoli 1424 (florence1429) and Fibindacci 1430 are the candidate families. They can be tried only
  against the ciphertext.
- Print: Guasti II 457-458 checked; no decipherment printed anywhere found.
- Key rebuild / retry: impossible without the ciphertext.

## Next steps

1. When `archiviodistatofirenze.cultura.gov.it` answers again: open MAP I nos. 150-207 and MAP II nos. 1, 375
   (the Faenza commission, Oct-Dec 1425) and look for cipher, a key table or a draft.
2. Order from ASF: Dieci di Balìa, Responsive, the October-November 1425 filza, the letter of Averardo de' Medici
   and Piero Guicciardini from Faenza, 27 October 1425 (and their other letters of 1425 from Faenza, as siblings).
3. With images: transcribe and test the Ricasoli 1424 key family (`targets/florence1429/key_extended.md`). If it does not
   fit, run a ciphertext-only homophonic attack on the pooled Faenza letters.

## Files

- `guasti2.txt`, `map_inv1.txt` (djvu texts), `decode/` (the 32 DECODE images, previews, crops). All git-ignored.
