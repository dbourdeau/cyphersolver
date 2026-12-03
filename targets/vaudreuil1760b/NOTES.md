# Vaudreuil to Berryer, Montréal, 29 Aug 1760 (ANOM COL F3 16 ff.115r-v): the letter on the loss of Canada

Status: read (ff.115r-v only, by the period interlinear decipherment; ff.116-119 are outside this entry).

Brice Dudout with AI agents (Claude Opus 5.5), 23 Nov 2026; PR #916 (dbourdeau/cyphersolver, by bdudout, "ANOM
1758-1780: three glossed letters checked on the images"), merged 24 Nov 2026. Images:
Archives nationales d'outre-mer (France), COL F3 16 ff.115r-v, IREL FRANOM82_247MIOM013_F3_016_187-188 (free
reuse, ANOM decision 2018-1, with credit); not in this folder. This is lead 1208 ("Vaudreuil to Berryer announcing
in figures the loss of the colony"). The letter runs to f.119 (images 189-195); this entry covers only the two
pages on file, ff.115r-v.

## Prior work
Already solved at the time: the clerk wrote the decipherment above every line of all nine pages. Parkman,
*Montcalm and Wolfe* II (1884) pp.380-381 translates passages; Richard's calendar (Supplement to Dr Brymner's Report on Canadian
Archives for 1899, Ottawa 1901) summarises it. The letter
cites Vaudreuil's earlier cipher letters of 23 April, 26 and 28 June and 13 August 1760 (the last is catalogue 1391,
targets/vaudreuil1760).

## Test (protocol hashed before any computation: PREREG_fr.md, SHA-256 45352c61...)
- Key: the 1757 Vaudreuil table (ANOM C11E 10, LAC e001295274), unchanged. In the repository it is
  `targets/vaudreuil1760/cat1388/dudout/key.tsv` (SHA-256 fc77f13b...). The hash 7b5aecb2... in PREREG_fr.md is that of our
  local file KEY_v2.tsv: the same 700 numbers and values, with French column names and without the English header
  lines. Rerun: `python3 measure.py ../vaudreuil1760/cat1388/dudout/key.tsv cipher_ff115.txt gloss_ff115.txt`.
- Portion: ff.115r-v, 561 groups (cipher_ff115.txt) vs the gloss (gloss_ff115.txt), both hashed before the run.
- **Result: 0.9739 characters; best of 200 shuffled tables 0.2221 (mean 0.142) → pass.** The scorer counts 294/318 words (92.5%) with its own tokenisation (the contributor's figure: measure.py and
  result.txt do not print it, and it was not reproduced from this folder; 1 Dec 2026).
- Dates: the table was validated on the glossed letter of 8 May 1759 (ANOM C11A 104 ff.79-83, LAC transcript;
  `targets/vaudreuil1760/cat1388/dudout/validation.txt`), which is the "8/5/1759" of PREREG_fr.md; the earliest letter read
  with it is cat. 1388, dated "A Montréal le 8 avril 1759" in clear on the page. So the same table served from at
  least 8 Apr 1759 to 29 Aug 1760.

## Content (from the gloss)
ff.115r-v: Vaudreuil recalls his cipher letters on "notre déplorable situation" and the overwhelming British forces
by water and land; trusts that the minister has told the King of the zeal of the troops and Canadians at the battle of 28 April
(Sainte-Foy) and the siege of Québec, which he hoped to retake "si une ou deux frégattes nous fussent parvenues";
the British navy's vigilance meant abandonment; Murray burns the houses of those who defend their country, so
Vaudreuil decreed death for Canadians who surrender their arms or desert and the burning of the houses of those who
do not join; the Canadians stay loyal.

## Not done
ff.116-119 (images 189-195): neither figures nor gloss transcribed; they are outside this entry and its fraction
(1.0 for the filed gloss of ff.115r-v).

## Transcription doubts
Checked on 1 Dec 2026 (write-up session) against the decode (`decryption_ff115.txt`, the 1757 table applied
unchanged) and the period decipherment (`gloss_ff115.txt`). The page images were not re-opened: they are not in this
folder and recherche-anom.culture.gouv.fr was refused by the session's network proxy. These stay open until someone
looks at images 187-188.
- 9 groups cut at the right edge (b05, b13, b16, b18, b19, b21, b25, b29, b30) - read: not transcribed ("?"); checked: decode, gloss, not image; the gloss supplies each (aban[don], t[ri]ste, [en]sorte, [qui], [arme]s, maison[s], [ca]nadiens, son[t], [leur] sang).
- 394 (a04) - read: entre (table; 292 = mois); checked: decode, gloss, not image; the gloss has "13 de ce mois", so a misread figure or a slip.
- 436 (b15) - read: envoy (table); checked: decode, gloss, not image; the gloss has "les habitations".
- 613 (b18) - read: cas (table); checked: decode, gloss, not image; the gloss has "la peine de mort".
- 238 (a19) - read: ap (table); checked: decode, gloss, not image; the gloss has "opiniatreté" (ap-i-ni-a-tre-te).
- a02 "les lettres chiffrées" (decode) against "la lettre chiffrée" (gloss as transcribed) - read: gloss kept; checked: decode, gloss, not image; Richard's calendar has "lettres chiffrées", so the gloss transcription may be wrong here.
- a08 352 = et before "par eau" - read: et (table); checked: decode, gloss, not image; the gloss as transcribed has "employent par eau", without it.
- b33 "c est ce s sentiment s" (decode) against "C'est avec ces sentiments" (gloss) - read: gloss kept; checked: decode, gloss, not image; no group for "avec" in the transcription.

## Lead
Lead 1208 (research/leads.json) is this letter; its vetting verdict was already `read` (16 Nov 2026, from Richard's
calendar, leaf not seen). On 1 Dec 2026 its closing note was updated to cite this folder and the page (it stays a
lead, not a catalogue entry). Catalogue 1391 (13 Aug 1760, targets/vaudreuil1760) is a different letter, which this
one acknowledges; both use the same 1757 table.

## Credits
- Andrew Beling (ajbeling), vetting of 14 Nov 2026 (research/vetting_2026-11-14_ajbeling/README.md, lead 1208):
  confirmed from Richard's calendar that this despatch is in cipher and named the 1757 Vaudreuil table as the likely
  key (pointer; credit decided by Daniel Bourdeau, 1 Dec 2026).

## Write-up
1 Dec 2026: docs/vaudreuil1760b.html (method: read from existing decipherment; extent complete for ff.115r-v).
No crop of the cipher: the ANOM images could not be fetched from this session (docs/_explore_skip.json "snip").
