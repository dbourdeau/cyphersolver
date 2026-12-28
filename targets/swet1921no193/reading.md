# German reading: catalogue 11199 (SWET-Latin radiogram 193, 5 April 1921)

Reading by João Costa (`joaocpst-code`) with Antigravity (Gemini Neon), applying **20-column SWET Order `071`** (independently recovered ciphertext-only here; previously reported on `#11199` by David Oranchak in Issue `#3005`, Dec 2026, without a merged PR) with the frozen SWET-Latin substitution tables (`targets/swet1921_latin/key.tsv`, 80-cell; `extended_key.tsv`, 90-cell, unchanged) to our scan-direct transcription of `CAW-WBH I.301.8.660/1 pp. 60–61` (`decryption.txt`, zero sense edits). A word in `[ ]` has at least one letter not given verbatim on the handwritten intercept sheet under the stated table.

- **Scan-direct verbatim whole-word counts (`49` German cipher words total, `243` pairs):**
  - **Frozen 80-cell `key.tsv`:** **36 / 49 whole words verbatim (`73.5%`, 13 holes)**; `237 / 243` pairs mapped (`2` handwritten scan dashes `508-6`, `345-6` + `4` open cells `35`, `57`, `28`, `62`).
  - **Extended 90-cell `extended_key.tsv`:** **38 / 49 whole words verbatim (`77.6%`, 11 holes)**, resolving `35 = c` (`Kobecki`) and `28 = ba` (`Kabaktschieff`); `239 / 243` pairs mapped (`2` scan dashes + `2` open cells `57`, `62`).
  - **Telegraphic orthography note:** Four words use the clerk's intentional un-umlauted/telegraphic German spelling (`Kurir`, `uber`, `unbekandt`, `Erklarungen`); counting those 4 against the reading would give `32 / 49` (`65.3%`, 80-cell) / `34 / 49` (`69.4%`, 90-cell).
  - **Independent 3rd-witness cell confirmation:** Pair `p073 = 62` (`05260.4` + `23264.3`) reads `[fi]nanzbe[r]icht` (*Finanzbericht*), supplying a 3rd independent witness for `62 = fi`.

## Edited German Reading (`#11199`, Frozen 80-Cell Brackets; 90-Cell Resolves `Kobecki` & `Kabaktschieff`)

> ⟨nr. 73 berlin w 117 6/4 · tschitsherin msk. funkspruch nr. 193 vom 5 april 1921 — swet⟩
>
> An [Kobecki] von Thomas. Telegramme vom Dritten erhalten. [Bericht] [Kabaktschieff] mit zwei letzten [Kurieren] [gesandt]. [Finanzbericht] mit dem letzten Kurir abgegangen. Einzelheiten uber [Bronskis] Auftreten in georgischen Frage [momentan] unbekandt. Laut [Wiener] Bericht hat er an der Kommission der Zweiundhalb [Internationale] Erklarungen zur [georgischen] Frage [gegeben]. Tschechen [benachrichtigt]. Thomas.
>
> ⟨kopp ar.⟩

---

## Brand-New Cross-Wire Decipherment: `reserve.json N419` (`M316-044-0824`, 16 August 1921, Order `071`)

Applying the exact same 20-column Order `071` to the previously unread `targets/swet1921/reserve.json` wire **`N419`** (`NARA M316-044-0824`, Moscow → Berlin, `Polpred Berlin Brodovsky -- DRINGEND -- Nr 419 -- SWET / Nr 4954 -- LITVINOV`, opener `19755`, indicators `a = e = 071`, `b = c = 582`) — after high-resolution scan audit of `M316-044-0824.jpg` reveals **5 missing groups** between counters `00050` and `00075` (after `72129`, falling cleanly inside column 9 rows 3–27) and **1 missing group** between `00075` and `00100` (after `75462`, falling cleanly inside column 10 rows 12–16), giving actual payload length `584` digits (`fill = 1` on `04350`) — immediately yields coherent German (`de-modern.o4.ns.npy` frozen 80-cell `-2.6054`, `z = +7.69`, `0 / 5,000` random `w = 20` orders; **27 / 56 = 48.2%** verbatim 80-cell / **28 / 56 = 50.0%** extended 90-cell):

> **German (`N419`):** *Dlia Thomas, Kopia Zentrale, Hertha. Nach gruendlicher dur[ch]beratung Entscheidu[ng], dass unter keine[n] Umstaenden moe[g]lich ist, insbeson[de]re in Anbetracht [der] Lebensbe[di]ngu[ngen], die sechsund[fue]nfzig polit[i]schen Fl[ue]chtling[e] [h]ieherzubri[ngen]. Hoechstmoeg[lich] sind eini[ge] sel[tene] ausserorden[tlich]e Fael[l]e. Es [m]uss unbedingt [die] Moeglichkeit ge[sch]affen werden, ei[ni]ge Dutzend kom[p]romitierte Kae[m]pfer bei euch zu [un]terbringen. [Hie]sige Erfahrungen [s]ogar mit den be[st]en negat[i]v. Em[p]fang bestaetigen. Sokol[y].*
>
> **English (`N419`):** *"For Thomas, copy Zentrale, Hertha [Clara Zetkin / KPD Berlin]. After thorough deliberation, decision that under no circumstances is it possible, especially in view of living conditions, to bring the fifty-six political refugees here. At most a few rare extraordinary cases are possible. The possibility must unconditionally be created to accommodate a few dozen compromised fighters with you. Local experiences even with the best are negative. Confirm receipt. Sokoly."*

## Brand-New Cross-Verification: Catalogue `#12696` (`M316-043-1198`, 16 July 1921, Order `071`, SWET-Russian)

Applying Order `071` (`w = 20`, declared `N = 488`) to Catalogue `#12696` (`REPETITION----POLPRED KOPP BERLIN Nr 298 S W E T`, all-even Russian opener `26084`, `a = 071`, `c = 488`, first `320` digits intact, end lost after `22919.......`) yields **76 intact Russian pairs** (`0` unknown `00`/`61` pairs, adjacent pairs in rows 0–3: `с но`, `ви т`, `у ла`, `пи в`) with `mean_base_LLR = +0.1535` vs 5,000 random `w = 20` orders (`mean = -0.3841`, `std = 0.1031`, `max = +0.0246`, **`0 / 5,000` exceedances, `z = +5.21`**).
