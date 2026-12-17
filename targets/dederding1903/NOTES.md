# Cipher postcard to August Dederding, Neunkirchen, 26 March 1903 (catalogue 5311)

Status: read in part

The writer asks August whether he caught cold, suggests skipping one Saturday meeting and asks him to write back. The apparent signature Ma[r]ia rests on a faint tick. The message is German, which resolves the catalogue’s language question. The strict count is 133 of 178 cipher words, with 45 holes.

**Read with known key.** [JOPPA5 (Tomáš Pavuk)](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1030/NOTES.md) matched the key of [HCP 1346](https://github.com/JOPPA5/hcsolve/tree/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1346), identified the high strokes for W and Z, and read B1–4 in part. On the 26 March card we finished B4 and read B5–7 and much of column A and panels C–F. Counting all of B4, which overlaps the earlier work, this area contains 647 of 771 transcribed signs (about 84%, or roughly 85% of the writing). Several stretches of A14–17 and A22–23, the end of A25 and C9 remain unread.

On 13 May 2015 [Norbert](https://scienceblogs.de/klausis-krypto-kolumne/2015/05/13/wer-loest-diese-verschluesselte-postkarte-aus-bonn/#comment-267268) explained that two upper marks indicate an umlaut on the Bonn card of 6 April 1904. The Bonn card uses 5 for U. The March card uses 9 with a low tick.

The reading joins B3–4 as *Mir geht es den Umständen nach ganz gut*. B4 ends *Wie geht es dir? [H]ast* and B5 continues *du dich nicht erkältet?* A marked zero occurs in both UMSTÄNDEN and ERKÄLTET. JOPPA5 had already suggested ä for B4. Paired upper marks also fit KÖNNTE, BEGLÜCKT and DAFÜR. The base digit assignments are unchanged. The next question, *Wie wollen wir es Samstag machen?*, connects with the request in A1–3 to write about Saturday.

[Cipher side](https://api.hcportal.eu/media/3150/cpc_1903-03-26_DE_Neunkirchen_DE_Neunkirchen__pic.jpg) and [other side](https://api.hcportal.eu/media/3151/cpc_1903-03-26_DE_Neunkirchen_DE_Neunkirchen__adr.jpg) from the Tobias Schrödel collection, Historical Cryptology Portal. The photographs are linked. Republication rights were not verified.

## How to check the text

The [transcription](transcription.tsv), [key](key.tsv) and [literal decryption](decryption.txt) follow the same row order as the [German reading](reading.md). The [English translation](translation.md) retains the gaps. The complete message is in cipher. Printed captions and postal addressing are outside the count. Brackets mark uncertain or supplied text. Each bracketed word or […] counts as one hole. Punctuation, case and word division are editorial.

The six paragraphs follow B, A, C, D, E and F in that order. Turn the picture counterclockwise to read B along the bottom and F beside the flowers. Turn it clockwise for A on the left and E above it to the right. Turn it upside down for C between the flowers and along the edge. D is at upper right in the original view. B has seven parallel rows. The neighboring strokes run the other way.

In the transcription a comma marks a low tick, an apostrophe a high stroke and a double quote the paired upper marks. A trailing question mark qualifies a digit. A free question mark stands for an unread sign. Replay uses the proposed readings of doubtful figures and leaves unassigned signs as question marks. The German text uses j for i in JA and normalizes ordinary accents in ÜBER, GLÜCKLICH and GEHÖRT. It retains GELÜCKE and WEIS. Brackets include the proposed missing e in GELIBTER, LIBLING and LIBENDEN and the second s of DASS.

The words ABEND and MORGEN survive amid the gaps in A14–17. A22–23 has AUCH NOCH GE / LIB followed by unread signs. The reading tentatively joins GE and LIB as [gelieb?] and leaves the rest open. A25 ends EHN MIR FORBEIST. A reading such as *fort bist* would require repairs. C9 gives HABE IUH MT NICHTS with shaky ticks. The extent of the illegible groups in A16–17 and A23 is unknown. Each […] counts as one word, the minimum supported by the spacing. The final ellipsis after C9 indicates that the sentence breaks off. Replay reports three unvalued word positions separately. All three count as holes in the whole-card figure.

Run `python replay.py` in this folder to check the literal output, validation pairs and word count. From the repository root run `python docs/_replay.py dederding1903 --check` and `python docs/_validate.py dederding1903`. The latter tests the full proposed transcription, including doubtful assignments. It measures language fit on the same text.

## Transcription doubts

- B1–3 - read: inn[i]g, geli[e]bter, Herzensaug[ust], Li[e]bling, [gelungen?]; checked: image, decode, transcription; JOPPA5 flagged the stroke near 5. The blot reaches the edge. The literal groups include GELIBTER, LIBLING and GELANGEN. The last vertical stroke of ALLES in B3 may be punctuation.
- B4–7 - read: Umständen, [H]ast, erkältet and ausset[ze]n; checked: image, decode, transcription; compare the upper pairs in B4–5. The shape after MACHEN looks like a question mark. The edge cuts into the B7 ticks. The same SAMSTAG appears at A3.
- A1–12 - read: schre[ibst], [böse] [sein] [oder], [hätte], [s]chreibe; checked: image, decode; 9/4/7, 5/3 and 2/9 can be hard to distinguish. A5 depends on weak ticks. HATTE in A7 needs an inferred umlaut.
- A14–17 and A21–25 - read: partial words around ABEND, MORGEN, Ha[st], au[c]h and [forbeist?]; checked: image, decode; flowers and the watermark cover parts of these lines. No secure continuation follows EHN MIR.
- A19–20 and D5 - read: zufri[ed]en, Ma[r]ia and Ma[r]i[a]; checked: image, decode; a low mark after 6 changes MAKIA to MARIA. One occurrence is watermarked and the other is cramped.
- C2 and C5–9 - read: [das], süs[s]en, [saget], ha[st], ka[nn] and partial C9; checked: image, decode; SAGET is the literal form where sagen would fit. The last row crosses print. Only fragments make sense.
- D1–4, E3 and F2 - read: Herzlic[h]en Ku[ss], [von?], d[e]i[n], all[ei]n and [Ein] [und] [Alles?]; checked: image, decode; the questionable 2 in D2 gives FON. F2 gives EITUNDALS. The familiar wording in both places is conjectural.

## Remaining gaps

- B1–3, B7 and A1–12 - blocker: illegible. Fine ticks merge at the edge and with the next row. The opening blot and the missing strokes in AUSSETZEN and BÖSE need a clearer view.
- A14–17, A22–23 and C9 - blocker: illegible. The flower print, watermark and narrow edge leave gaps. No other copy supplies the missing text.
- A19–21 and D1–5 - blocker: needs-physical-access. Pale ticks affect the name in both places and parts of the closing. A view of the original could distinguish the low stroke after 6.
- A25, C5–8, E3 and F2 - blocker: too-short. FORBEIST, SAGET and EITUNDALS have no matching parallel. The incomplete groups and isolated ticks allow more than one repair.

## Escalation

- [x] siblings - HCP 1346, signed August, supports the digit key. On 6 February 2016 [Norbert](https://scienceblogs.de/klausis-krypto-kolumne/2016/02/06/wer-loest-diese-verschluesselte-weihnachtspostkarte-aus-dem-jahr-1903/#comment-658918) linked the Christmas 1903 card to the Bonn card and named August Dederding and Maria Scheck. This supports Herzensaug[ust] and Ma[r]ia here. The faint ticks in the signatures remain uncertain.
- [n/a] clear-pages - The postal address identifies August Dederding but gives no clear copy of the message.
- [x] known-keys - Applied JOPPA5’s table from HCP 1030 including the high W and Z strokes. No separate key was linked on the portal record.
- [x] print - See PRIOR_ART.md for the Dederding reference and the searches for editions.
- [n/a] key-rebuild - The published digit key already reads the Saturday question. Checked the paired marks on other vowels.
- [x] retry - Rechecked the turns at the margins, both possible signature ticks and the B7 blot. Compared ERKALTET and ERKÄLTET and tried the marks both ways in the signature.

## AI disclosure

OpenAI GPT-6.3 Astra copied the six panels using JOPPA5’s published digit key and read paired upper marks as umlauts on this card. Anthropic Claude Opus 5.5 saw that reading before checking B4–7, parts of A and C, and D on the image and reapplying the table. OpenAI Codex prepared the files and checked the readings against the scans. No person collated the signs for this submission. See [earlier readings and search limits](PRIOR_ART.md).
