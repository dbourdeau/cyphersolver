# vazquez1924: Consul Vázques, Laredo, to Plutarco Elías Calles, New York, telegram of 28 October 1924

Status: read under the short-text floor (2 holes in 9 cipher words; README Conventions, 19 Nov 2026). Andrew Beling, with AI agents, 27 Dec 2026. Strict count 7 of 9 cipher words straight from the key (40 of 42 letters); the telegram is typed, so the count from the image alone is the same. The key was recovered from this telegram alone (no key sheet was found), guided by its clear words and by Calles's clear reply; hence the method label "key recovered based on adjacent plaintext", not ciphertext-only. Calles's office presumably read it at the time, since he answered the next day, but no decipherment survives in the file. No person has checked the image or the reading.

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [letters](transcription.txt)

> {Ruégole decirme esta vía} **qué día [pasará] usted por aquí**. {Igualmente desea} **saberlo [Gral.] Hurtado**. {Salúdolo. Medi[?]na Barrón. Cónsul Vázques.}

> *Please tell me by this channel* **what day you will pass through here**. *Likewise* **General Hurtado** *wishes* **to know it**. *Greetings. Medi[?]na Barrón. Consul Vázques.*

(Bold = in cipher; braces or italics = in clear on the telegram; [ ] = one wrong letter, mended.)

## How the page was seen

An AI agent (Claude Opus 5.6) opened El Colegio de México's public repository in Andrew Beling's own Chrome browser, with his permission, on 27 Dec 2026: one page at a time, at least 8 seconds apart, no script, and downloaded this file's PDF with the page's own Descargar button. This repository decided on 23 Dec 2026 that El Colegio stays closed to scripts and agents (`research/hunt_2026-12-23/mexico/README.md`); this file was reached by an agent browsing in that way, and the maintainers may weigh that. The site footer gives the licence as Creative Commons BY-NC-ND 4.0; this folder holds no image, only the link.

- Record: https://repositorio.colmex.mx/concern/archival_documents/tx31qn97s
- Scan, telegram on PDF p. 45: https://repositorio.colmex.mx/downloads/v979v706v?locale=es#page=45

## The document

MX CM_CFCE_0020_7081, Fondo Plutarco Elías Calles (55 PDF pages, mostly 1924, with letters of Alfonso Vázquez of 1932-33 on pp. 52-54; the catalogue names the correspondent "Vázquez, Alfonso (Cónsul)"). PDF p. 45 is a Western Union telegram, typed:

"69FY FDA 21/16 SUBJCT TO CORRECTN 27/16, LAREDO TEX 321P OCT 28 1924, GRAL PLUTARCO ELIAS CALLES WALDORF NY: RUEGOLE DECIREME ESTA VIA DPKECF RFDFGE PDZKE RUGFDPC IGUALMENTE DESEA DFYKGMU XGEM JPGZFEU SALUDOLO MEDI?NA BARRON / CONSUL VAZQUES". The name before BARRON has seven letter spaces: M E D I, a U-like stroke, a letter under an ink blot (the right half of an N?), A; read as *Medina* with one stray letter, not certain. It is clear text, outside the count.

Seven groups are in cipher (42 letters); the rest is clear. The figures in the heading ("21/16", "27/16") are the telegraph company's; what they count was not checked, and they are not part of the cipher.

## How the cipher works

One cipher letter for one plain letter (14 cipher letters occur), written in groups that run words together (QUEDIA, PORAQUI). Cipher D stands for two letters: Q before P (= u, as in *que*, *aquí*), S everywhere else. That is our inference from five occurrences (q twice, s three times). Cipher E shows the same pattern (d three times, a twice), and we treat its two a's as slips instead; that is the cautious choice, since it lowers the count. The key used here (key.tsv): F=a, Y=b, E=d, K=e, X=g, J=h, C=i, M=l, U=o, R=p, G=r, D=s/q, Z=t, P=u. No key sheet with this alphabet was found in the files seen.

## How it was found

The seven key files of the Calles archive (CFCE_0020_1061 to 1067) and the 1923 Galván key (`galvan1923`) were tried first and do not read it. Calles's clear reply, in the same file (p. 46, New York, 29 October 1924, to "I. Vazquez, Consul Mexicano, Laredo, Tamps."): "Oportunamente avisarele ruta seguire. Afectuosamente." ("I will let you know in good time which route I shall take.") With the clear frame ("Ruégole decirme esta vía ... igualmente desea ... saberlo"), that pointed to a question about his route. *Qué día pasará usted por aquí* fits the letter pattern of the first four groups (D for both q and s, F for each a); *saberlo* fits the fifth; then *Gral. Hurtado*, General J. Hurtado, who signs as "El Gral. Jefe de la Zona" a telegram dated N. Laredo, 12 January 1924, in the same file (pp. 26-27), fits the last two. The values found in one place are the same everywhere they recur.

A substitution solver that lets words run on was run as a check. With a Spanish word list that includes the answer words (pasara, usted, dia, gral, hurtado) and the two slipped letters counted as read, its best text is close to the reading (-86.4: "su idea pasara usted por a que | salir no gran hurtado"); 24 shuffled copies of the letters score no better than -102.9. On the telegram as sent, allowing 3 disagreements, it does not reach the sentence (-94.3, nonsense): the true reading needs 4 (the two slips and the two values of D). So the solver confirms the reading; it did not find it blind.

## The two mended words

*pasará* (RFDFG**E**) and *Gral.* (XG**E**M): in both, cipher E stands where F (= a) is wanted, and E is d elsewhere (*usted*, *día*, *Hurtado*). The same slip twice, probably the consul's or the telegraph operator's. Both are marked holes in the count.

## What was happening

Calles, elected president in July 1924, was in New York in late October 1924 (Waldorf in the address), on his way back from a journey abroad (general histories; not checked here against a source in this folder). The consul at Laredo, the main rail crossing to Mexico, asked which day he would pass through, for himself and for General Hurtado. Calles answered, to "I. Vazquez, Consul Mexicano, Laredo, Tamps.", that he would send word of his route; on 6 November, from New Orleans, he wrote (same file, p. 47, a handwritten draft) that he was sorry not to greet them on his return to Mexico for lack of time. Who "Medi?na Barrón" was, named in clear before "Cónsul Vazques", is not established here. The telegram was filed at Laredo, Texas; the replies are addressed to Laredo, Tamaulipas.

## What was read at the time

Calles's office presumably deciphered it on receipt, since he answered the next day; no decipherment or clear copy is in the file (all 55 PDF pages looked at). That is our inference.

## What was checked

All steps were run by Claude Opus 5.6 agents in Andrew Beling's session of 26-27 Dec 2026. decode.py applies key.tsv and checks decryption.txt; docs/_replay.py: 7 of 9 words exact, 2 marked, every difference marked. Independent check (27 Dec 2026) by a Claude Opus 5.6 agent that built none of it: it copied the seven groups from the image before seeing the transcription (all agree), re-ran decode.py and docs/_replay.py, checked the key letter by letter, and checked the pages cited (pp. 26, 27, 45, 46, 47). Its corrections (the letter count, the two E's, the name Medi?na, Hurtado's page and title, Laredo, Tamps., New Orleans, the page count) are made here. It did not re-run the solver figures; the solver script is in the working folder, not in this folder. No person has checked the image.

## Transcription doubts

- E (XGEM, third letter, group 6) - read: E; checked: image, decode, second copy; typed heavily over another letter; it gives d where *Gral.* needs a, so the word is a hole
- E (RFDFGE, last letter, group 2) - read: E; checked: image, decode, second copy; it sits above the line; it gives d where *pasará* needs a, so the word is a hole

## Remaining gaps

- **The two mended words *pasará* and *Gral.*** - blocker: needs-physical-access; one wrong letter each on the only copy (the received telegram; one E is typed over another letter, the other sits above the line). The sending form at Laredo would settle whose slip it was. The sense is not in doubt.
- **Who Medina Barrón was** - blocker: needs-physical-access; not identified from the file. Not needed for the reading.

## Escalation

- [x] siblings: the 55 pages of CFCE_0020_7081 looked at; the Calles key files 1061-1067 tried; the February 1924 files 2286, 4977, 3039 and 2821 looked at for keys (2286 records a key sent to General Enríquez on 7 February 1924, not this one).
- [x] clear-pages: no decipherment of this telegram in its file.
- [x] known-keys: the seven Calles key files and the Galván key of 1923 do not read it.
- [x] print: this repository (gh search code by shelfmark), its pull requests and issues, and web searches: nothing on this telegram.
- [x] key-rebuild: the key is rebuilt from the telegram itself; solver check described above.
- [x] retry: the image looked at again for the two slipped letters: both are E in shape; the E of XGEM is typed heavily over another letter, and the last E of RFDFGE sits above the line, which suggests the slips were corrected or retyped on the form.
