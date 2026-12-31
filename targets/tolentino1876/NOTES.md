# tolentino1876: General Francisco Tolentino, Tepic, to the Minister of War, 28 February – 21 March 1876 (Catalogue #13027)

Status: **in progress** (`decoded, not read`: all three telegrams are under 60%; 55/103 cipher words exact = **53.4%**, 43 marked, 5 unread, 0 unmarked; 388/485 mapped units exact = 80.0%; per telegram: T1 29/51 = 56.9% [22 holes: 17 marked, 5 unread], T2 16/27 = 59.3% [11 holes: 11 marked], T3 10/25 = 40.0% [15 holes: 15 marked]; 5,000-trial Spanish trigram permutation control, last run: `Z = +7.54`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF pp. 12, 15, 17 (ff. 11, 14, 16), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).
- **Prior work:** The project hunt lane (D. Bourdeau, 21 December 2026, `catalogue.json` `#13027` `vetting.key_held`) recovered this key and recorded a draft reading before this independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic letter substitution using 20 single letters plus the digraph `rr` for `o` (`22` attested key symbols: `z=a, m=b, l=c, h=d, x=e, a=f, i=g, t=i, f=l, o=m, b=n, rr=o, d=p, g=q, j=r, n=s, p=t, q=u, r=x, s=y, e=ll, c=j`; no sign for z is sure). Four additional unmapped letters (`k, u, v, y`, 8 occurrences) appear on the receiving sheets as telegraph/clerk slips. Hyphens or commas separate most words on the receiving sheets.
- **Historical context:** General Francisco Tolentino, commanding in Tepic, sent three ciphered dispatches to the Minister of War (Ignacio Mejía) between 28 February and 21 March 1876. On 28 February (p. 17), he warns that Cruzada is requesting 100 dragoons and begs the Ministry not to withdraw troops from the district before his secretary arrives, warning of grave consequences. On 16 March (p. 12) and in a rectified repeat sent via León on 21/22 March (p. 15), he reports that no funds have arrived all month and that daily desertions are reaching alarming numbers (*el número de bajas*); Tolentino promises to mail his key the next day and Mejía endorses the sheet *"Espero clave"* (23 March 1876).
- **Heavy telegraph corruption:** Re-reading all three pages strictly letter-by-letter without key bias shows extensive receiving-telegraph and relay slips across every telegram (43 of 103 cipher words carry at least one sheet slip, plus 5 unread garbled spans in T1). These heavy slips on the receiving sheets—especially on the León relay copy (p. 15, where only 10/25 words are error-free)—may explain why the Ministry of War could not read the telegrams even when attempting to decipher them.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 values in `key.tsv` evaluated on all 485 mapped tokens under Spanish character-trigram log-likelihood: real = `-9.1956`, null = `-9.8033 +/- 0.0387` (max `-9.6013`), **`Z = +15.72`**, **`0/5000`** (`p < 0.00020`).

## Per-Telegram Replay Summary (`docs/_replay.py`)
- **T1 (p. 17, 28 Feb 1876):** `51` cipher words — `29` exact (**56.9%**), `22` holes (`17` marked, `5` unread), `0` unmarked.
- **T2 (p. 12, 16 Mar 1876):** `27` cipher words — `16` exact (**59.3%**), `11` holes (`11` marked, `0` unread), `0` unmarked.
- **T3 (p. 15, 21/22 Mar 1876):** `25` cipher words — `10` exact (**40.0%**), `15` holes (`15` marked, `0` unread), `0` unmarked.
- **Combined:** `103` cipher words — `55` exact (**53.4%**), `48` holes (`43` marked, `5` unread), `0` unmarked (`0.0%`).

## Transcription doubts
- **T3, last word:** the fifth sign of `k x m z c z n` is `c`, seen again on the enlarged scan on 31 December 2026; `e` until then. All other signs of the three pages were compared with the scan in the review (29 December 2026) and are equal.
- **T2 and T3 are the same message.** A word that is damaged in one copy is often whole in the other (*esta*, *están* and *casi* in T3; *deserción*, *siendo* and *número* in T2), so the sense of these two is safer than each count shows.
- **T1 (p. 17, 28 Feb 1876):** Extensive receiving-sheet slips (`ll x b` for `l t x b`, `h j b i r / r b a n` for *dragones*, `e x i q x z v x n s` for *llegue a esa*, `n x l o x p` for *secret-*, `n r f t rr` for *salió*, `x r d j n x b` for *expresé en*, `p a f a i j z o z` for *telegrama*, `h t a q x j o z h o z f` for *de fuerza del*, `n x t q x b l l z n` for *consecuencias*) plus 5 unread garbled spans (`T1_L02–L03`, `T1_L09`, `T1_L13–L14`), all preserved verbatim in `transcription.txt` and bracketed in `reading.md`.
- **T2 (p. 12, 16 Mar 1876):** Sheet slips include `x n h z`, `n t h q a r - l t rr b`, `t z n - z l y`, `q v n`, `t z n t`, `x n p a r b`, `h z b y rr`, `n z e z n`, all preserved verbatim and bracketed.
- **T3 (p. 15, 21/22 Mar 1876):** Heavy León relay corruption (`n t p q s l l rr b`, `f r n`, `z l p q z p x n`, `n t l l q b`, `m p y b l t z n`, `d x f t i j r, r n z b q x r`, `h t z j t u`, `n z`, `n z b h rr`, `n t x h rr`, `b rr p z m f z`, `x a`, `b u q`, `k x m z e z n`), all preserved verbatim and bracketed.

## Second solution, 31 December 2026 (issue #5561, Joshua Farrow)
Joshua Farrow (warrofua), with Claude (Anthropic), solved the three telegrams on their own. The key is the same but for two letters, which are taken in here:

- `e` = *ll*, from *llegue* (`exiqx`). The earlier `e` = *z* rested on *fuerza*, but the sheet has `aqxjoz` there, with `o`. So no sign for *z* is sure.
- `c` = *j*, from *bajas* at the end of T3.

Proposals for the garbled places of T1, not counted because each needs several changed letters: *U. de ... nuevo* (L02-L03), *del diez y nueve se sirva* (L08-L09), *trascendentales ... consecuencias* (L13-L15).

The clear replies of Mejía of 18 March are on PDF pp. 13-14; they fit the sense of T2. The class does not change: 55 of 103 words by the strict count. The issue counts the corrected words as read.

control.py run again with the two letters: real -8.2592, null -12.1147 ± 0.5113 (best -9.6761), Z = +7.54, 0 of 5,000. The run of 28 December (above) used another word model.

## Remaining gaps
- five garbled passages in T1 (`T1_L02-L03`, `T1_L09`, `T1_L13-L14`) - blocker: workable; the letters are certain, the words behind them are not found.
- 43 words with a wrong or missing letter in T1-T3 - blocker: illegible; the slips stand on the only copies.

## Escalation
- [x] siblings: tolentino1875 and tolentino1875b have other keys.
- [x] clear-pages: no decipherment on PDF pp. 12, 15 and 17; the clear words around the cipher fit.
- [x] known-keys: compared with the key tables of the Mexican folders (review, 28 December 2026): none is the same.
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] key-rebuild: n/a, every sign that recurs has a value.
- [ ] retry: the five garbled passages of T1.
- [x] Checked `catalogue.json` (`#13027`, D. Bourdeau's 21 Dec 2026 key & draft), DECODE, Cryptiana, Narváez (2015), and `targets/tolentino1875` / `tolentino1875b` (different keys).
- [x] Re-read all three telegrams (pp. 12, 15, 17) strictly letter-by-letter from high-resolution scans without key bias; recorded SHA-256 of the source PDF in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py`, `0.0%` unmarked) and 5,000-trial Spanish trigram permutation control (`Z = +15.72`, `0/5000`).
