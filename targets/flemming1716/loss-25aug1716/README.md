# Two Loss letters of 25 August 1716 read with key v1 unchanged

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/04 (digital copy
`https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/NNNN.jpg`). Chancery copies,
sent on to Flemming, of two letters that von Loss, Saxon envoy at Copenhagen, wrote on 25 August 1716, in clear French
with runs of figures in the cipher of this target (`../key/key_v1.tsv`). Neither is the 25 August letter of ff. 60v-61r
already in `../loss-aug1716/`. L and R are the left and right pages of a file.

| Letter | Source | Groups | Readers agreed | Unread | Strict cover | 1,000 shuffled keys, max |
|---|---|---|---|---|---|---|
| Loss to Flemming, Copenhagen, 25 Aug 1716 (the court-martial in the affair of Kavenac) | f. 46r-v, files [0062](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0062.jpg) R and [0063](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0063.jpg) L | 78 | 75 (all three readers) | 1 | **0.961** (73/76) | 0.725 |
| Loss to Manteuffel, Copenhagen, 25 Aug 1716 (Prussia, the Czar and the Polish troubles) | f. 25r-v, files [0035](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0035.jpg) R and [0036](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0036.jpg) L; contemporary clear copy ff. 26r-27r, files [0037](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0037.jpg) R and [0038](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0038.jpg) | 281 | 267 | 13 | **0.888** (223/251) | 0.676 |

Both clear the pass mark set before decoding (strict word cover of at least 0.85 and above every one of 1,000 shuffled
keys). The second letter is the closer to the mark (0.888). These are applications of a known key, not held-out tests,
and they are not first decodes: **both letters were decoded on 6 Dec 2026 by an earlier AI agent of ours**, and the
reading below repeats that work under a frozen protocol with fresh transcriptions.

**What the second letter adds.** Above most of its runs a contemporary hand has written the plain text, and the same
letter survives in a contemporary clear copy ("Copie de la lettre à S.E. Mr. le B. de Manteufel en datte du 25 d'aout
1716", ff. 26r-27r). Both agree with the decryption wherever the key gives letters, and they give the sense of codes
that this target lists as unidentified or outside the key:

| Code | Places | Gloss over the figures | Clear copy at the same place | What it gives |
|---|---|---|---|---|
| 203 | 4 (runs 2, 3, 11, end of 12) | "Mr. Kniphausen" each time | "Mr de Kniphausen", "Kniphausen" (three times) | Kniphausen (not in the key or NOTES) |
| 195 | 2 (runs 15, 17) | "à Berlin"; "la cour de Berlin" | "à la Cour de Prusse"; "ladite Cour" | the Prussian court (listed as unidentified) |
| 137 | 1 (run 16) | "V.E." | "V.E." | the addressee, Manteuffel, in a letter to him (listed as unidentified as 137/437); that 137 is Manteuffel's own code is an inference |
| 169 | 1 (run 9, "[169] e [c] a s existant") | "ce cas existant" | "ce cas existant" | stands where c is wanted (one place; not in the key) |
| 96 | 1 (run 7, "la sa[96]e") | "la Saxe" | "la Saxe" | x, which NOTES infer from context; here a contemporary witness |
| 100 | 1 (run 14, "dolgoruk[100]") | "Dolhoruki" | "Dolgorucky" | y, as NOTES say the slip's 97-100 do everywhere read |
| 196, 154, 158 | 4, 1, 1 | "le R. de Prusse", "S. M. Pruss."; "les confédérés"; "de Pologne" | "le Roy de Prusse", "Sa M. pr.", "S.M. pr."; "les confederés"; "de Pologne" | the 1925 slip's values, confirmed |

The key is unchanged: none of these values is added to it, and all of them stay holes in the scores.

**How it was done.** Before any group of either letter was transcribed for this check, a protocol fixed the key (v1
unchanged), the frozen round-1 scripts, the pass mark and the two letters (`freeze/PROTOCOL_c1.md`). Its manifest
(`freeze/MANIFEST.sha256`: the four frozen scripts, byte-identical to `../verification/r1_2026-12-05/scripts/`, the
lexicon and the protocol) was hashed and the hash alone was stamped by an RFC 3161 time-stamping authority (DigiCert,
10 Dec 2026 04:06:06 GMT; check with `openssl ts -reply -in freeze/manifest.digicert.tsr -text`). The order of stamp and
transcription rests on local file times: the first transcription was hashed at about 04:11 GMT and the settled files at
04:22 GMT. Readers (all AI agents of ours, Claude Opus 5.5; files in `transcription/raw/`):
- Letter to Flemming: `_A`, this check's reader, from enlarged crops, before opening any earlier file; `_B` and `_C`,
  the two transcriptions of 6 Dec 2026 (the second of these was made by a reader who already knew the proposed date and
  sense), put into the same layout with their values unchanged.
- Letter to Manteuffel: `_A`, this check's reader; `_B`, a helper that never saw the key, any decode or `_A`, working
  from its own crops. The 6 Dec work had transcribed only the name codes and one run of this letter; it agrees with both.
Where readers differed, this check's reader looked at an enlarged crop of that one group without decoding it and took a
reading only if the image decided it; otherwise the group stays `{a|b}` and is unread (`transcription/settlement/`).
Each settled file was hashed before it was decoded; each letter was decoded once and scored once. The interlinear
glosses were written down before decoding and compared afterwards.

**Disclosure.** This check's reader knew key v1 (it is published here) and, from our own lead list, a one-line summary
of the 6 Dec result (78 groups in the first letter, an unexplained 888, 203 glossed as Kniphausen, 195 as Berlin, 137 as
V.E.). It had not seen any transcription, decode or reading of either letter.

**Check without the settlements.** Each transcription scored alone with the same frozen scripts also passes:
Flemming letter 0.961 (`_A`), 1.000 (`_B`), 1.000 (`_C`), shuffled maxima 0.736 to 0.750; Manteuffel letter 0.898
(`_A`) and 0.898 (`_B`), maxima 0.689 and 0.691.

`python3 -I verify.py [path/to/fr_words.json]` (from this folder) checks the frozen scripts and lexicon against the
manifest, the settled files' hashes, rebuilds both decryptions with the frozen round-1 scripts and reruns both scores:
all as recorded (run twice, 10 Dec 2026).

No image, crop or derivative is included. Credit: Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden.

**Who read them before us.** The letter to Manteuffel was deciphered at the time: the interlinear glosses on f. 25r-v and
the clear copy on ff. 26r-27r are contemporary; who wrote them, and whether one was made from the other, is not known.
Our reading of it is therefore a check of a period decipherment, not an independent first reading. The letter to
Flemming carries no decipherment, and no earlier reading of it was found (the target's prior-art searches); its date
and subject were found in our survey of the volume on 6 Dec 2026. Dr. Feldman (Kraków, 1925) recovered the main
alphabet. Dockets at the foot of both copies refer them to letters of Manteuffel of September 1716.

**What rests on one reader.** The clear French around the cipher, the glosses and the clear copy were read once, by
this check's reader, and are given approximately. The cipher groups were read two or three times.

**Notes made after decoding (the settled files are not changed; the protocol allows no re-settling).**
- Flemming letter, run 2 group 5: settled 81 (two readers; the image shows a closed upper loop) gives "gagnsroit";
  this check's first reading, 31, gives e ("gagneroit"). The clerk may have miswritten, or 31 is right.
- Flemming letter, run 2 group 47 `{20|30}`: 30 (e) gives "longueur"; 20 (c) does not.
- Manteuffel letter, run 17 group 27: settled 71 (p) gives "là-dessus pt"; the clear copy has "là-dessus, et", which 31
  (e) would give. This check's reader had first written `{71|31}`.
- Manteuffel letter, run 1 group 2 `{54|34}`: the clear copy's "vouloir" wants o (64-67), which neither reading gives;
  the group is probably misread by both readers.
- The other unread groups of the Manteuffel letter are all settled by the sense and the clear copy in the same way
  (16 b, 29 e, 85 t, 20 c, 77 r, 82 s, 120 o, 80 s, 88 u, 90 u); they stay unread in the scored file.
- Clerk's departures in the cipher, against the clear copy: "pou empecher" (r missing), "beacoup", "gollofiin"
  (48 i where k is wanted), "le c" and "le pr" for "le comte de" and "le prince"; in the Flemming letter "trainroit".

**The maintainers' notes on the August papers.**
- Group 11, possibly a null in this period: it does not occur in either letter, so these letters say nothing about it.
- 713 and 722: they do not occur here.
- 888 (Flemming letter, run 1): it stands inside "conj[888]onctures", where no letter is missing, like the groups of
  500-1110 that NOTES read as nulls; read as a null here (inferred). It is not 203 or any other name code.
- Unmarked departures: in the texts below, every place where the reading departs from the unedited decryption is in
  square brackets, with what the decryption has.

**Unread groups** (left as `{a|b}` in the settled files): Flemming letter r2 g47 {20|30}. Manteuffel letter r1 g2
{54|34}, g20 {52|53} (both l); r5 g1 {196|198}; r6 g5 {68|88}; r7 g9 {16|76}; r8 g23 {29|39}, g24 {65|85}; r9 g3
{20|28}; r12 g11 {74|77}; r15 g1 {82|32}; r17 g1 {120|126}, g6 {60|80}, g25 {80|90}. Run 1 g20, run 8 g24 and run 17
g25 were doubtful for both readers alike.

## 25 August 1716: Loss to Flemming (Loc. 00695/04, f. 46r-v; Dresden files 0062R-0063L)

Heading: "Copie de la lettre de Mr. de Loss, à S.E. Mgr. le C. de Flemming, datée à Cop. le 25. d'août 1716".
Loss has received Flemming's orders of 3 August. He has had the acts and sentence of the court-martial in the affair of
Kavanac or Kavenac (both spellings; first letter K or R) for some time but held back; he showed the sentence privately to Baron Schaphiroff and to
Tolstoi. Both told him they did not think it satisfactory: three of their people had been killed by ours, and Kavenac,
if not the killer himself, was answerable for not securing the culprits, who were men under his command. They told him
that the sentence:

> ... produiroit de fort mauvais effets pour les intérêts du Roi m[on] m[aître] **dans les conj[888]onctures
> présentes**, outre qu'il étoit constant que S.M. Cz., bien loin d'y acquiescer, demanderoit ... une satisfaction plus
> éclatante au Roi ...

They advised him to write to his court so that the King, of his own accord, would declare himself dissatisfied with the
sentence and order the case re-examined before the Czar asked for it; this would please the Czar,

> ... et par là on **gagn[e (decryption: s)]roit aussi du tems et traîn[e]roit l'affaire en longu[e (unread {20|30})]ur**.
> Nous sommes convenus ...

Decryption (unedited, `decryption/04-0062.txt`): run 1 "danslesconi[888]oncturespresentes", run 2
"gagnsroitaussidutemsettrainroitlaffaireenlongu[?]ur".

## 25 August 1716: Loss to Manteuffel (Loc. 00695/04, f. 25r-v, files 0035R-0036L; clear copy ff. 26r-27r)

Heading of the cipher copy: "Copie d'une lettre de Mr. le B. de Loss, datée à Coppenh. le 25 d'août 1716"; the clear copy
names Manteuffel as the addressee. Loss writes on the Czar's court and the Prussian king's part in Polish affairs, his
talks with Schaphiroff and the Vice-Chancellor, and what Kniphausen told him. Cipher passages, decryption first, then the
reading (square brackets: anything the decryption does not give as written, with the decryption's letters; name codes as
glossed):

| Run | Decryption (`decryption/04-0035.txt`) | Reading |
|---|---|---|
| 1 | u[?]uloirporter[196]aseme[?]erdesaffairesde[Pologne] | v[o (unread)]uloir porter [196 le Roi de Prusse] à se mê[l (unread)]er des affaires de [158 Pologne] |
| 2, 3, 11 | [203] | [203 Kniphausen] |
| 4, 10 | [196] | [196 le Roi de Prusse] |
| 5 | [?] | [{196\|198}, glossed "S. M. Pruss."] |
| 6 | ento[?]tcas | en to[u (unread)]t cas |
| 7 | siletoit[?]esoinpouempecher[les confédérés]denuahirlasa[96]e | s'il étoit [b (unread)]esoin pou[r] empêcher [154 les confédérés] d'envahir la Sa[96 x]e |
| 8 | lahardiessedetenterun[?][?]elleentreprise | la hardiesse de tenter un[e (unread)] [t (unread)]elle entreprise |
| 9 | [169]e[?]asexistant | [169 c]e [c (unread)]as existant |
| 12 | lefairepa[?]lerunpeuplusclairementa[203] | le faire pa[r (unread)]ler un peu plus clairement à [203 Kniphausen] |
| 13 | lecgollofiin | le c[omte] Gollof[k (decryption: i)]in |
| 14 | leprdolgorukx | le pr[ince] Dolgoruk[100 y (decryption: x)] |
| 15 | [?]ollicitera[195] | [s (unread)]olliciter à [195 la cour de Berlin] |
| 16 | [137] | [137 V.E.] |
| 17 | [?]npre[?]satbeacoup[195]ladess[?]spt | [o (unread)]n pre[s (unread)]sât bea[u]coup [195 la cour de Berlin] là-dess[u (unread)]s [e (decryption: p)]t |
| 18 | enpolognelanouuelledeladeroutedesturcs | en Pologne la nouvelle de la déroute des Turcs |

The clear copy and the glosses have every one of these passages; the readings in brackets above agree with them.
