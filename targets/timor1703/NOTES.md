# timor1703: Timor (Lifau), 29 Sep 1703, governor Coelho Guerreiro to King Pedro II (AHU)

Status: in progress. **Key only, no new reading: the plaintext is the contemporary clear copy filed with the letter.** Class: not read (decoded, not read). Method: key recovered based on adjacent plaintext (the clear copy "Copia da carta q escrevo a S. Mg.e" and a marginal decipherment in brown ink on m0073). No `reading_review` is recorded and none is claimed.

Credit: the Arquivo Historico Ultramarino (Lisbon) for the file; the clerk who made the clear copy and the marginal decipherment at the time (name unknown) for the plaintext. Transcriptions, key and measure: Brice Dudout with Claude agents. **No image is in this folder:** the AHU images carry no explicit licence; text transcriptions only, with the shelfmark.

## The document

AHU_CU_TIMOR, Cx. 1, D. 15 (PT/AHU/CU/083/0001/00015), Anexo 2: letter signed by Antonio Coelho Guerreiro, governor and captain-general of Timor and Solor, to King Pedro II, Lifau, 29 September 1703 (images m0073-m0089, cover m0090; the scan order of the bifolia is scrambled: m0074 is followed by m0077, m0075-m0076 are clear). A mixed letter: running clear text with enciphered passages (proper names, numbers, intentions: Batavia, Dutch, ...). The contemporary clear copy is on m0091-m0100.

## The system (analysis)

Homophonic substitution, exactly two homophones per letter (Portuguese alphabet without k and w; u/v merged; no distinct j or y). Symbols are one- or two-digit numbers and digit-letter pairs (2x, h4, 9n, b2, vl, z5...). Every three-digit number is a null (38 distinct ones in A, about 30% of the groups). No nomenclator group (code for a word or syllable) was observed. `K1_key.tsv` lists 76 groups with a letter value (23 letters; a few single-attestation entries are flagged in the file); the transcriptions hold 80 distinct groups, 34 of them three-digit nulls.

## How it was done

1. Prior art (2 Nov 2026, re-checked 20 Dec 2026): nothing in the cyphersolver clone (87f0c4ba, 18 Dec 2026), its pull requests or issues except the lead in issue #218 (closed), which lists this letter with its validated key. DECODE (logged-in browser, 2 Nov 2026): "Timor", "Ultramarino", "Guerreiro" give 0 records. No study of the cipher found. Historiography not consulted online: Boxer 1940, Leitao 1952 (the content is probably printed or summarised there), the 1956 "Livro de Razao" is an account book, not a letter book. Cryptiana, Lasry/Biermann and the Schmeh blog were not searched site by site.
2. Protocol written and hashed 2 Nov 2026, about 22:15 CET, before any transcription: SHA-256 `7abc6d5ff85855e3a43083ea74d7deea33cb37996781f8f1ae6115b954b0c14b` (the French working file `PROTOCOLE.md`, not in this folder). It fixed learning part A = m0073-m0077 and held-out part V = m0082-m0083, the normalisation and the criterion: characters >= 0.85 and >= best of 200 witnesses + 0.30; one measure.
3. Transcriptions frozen before decoding (`A.txt` `59758a30...`, `V.txt` `22cad1dd...`, `V_ref.tsv` `beffe68b...`; the V reference was copied from the clear copy before V was decoded). Key learned on A only by hard-EM alignment per passage, reviewed by hand (ambiguous homophones settled by majority: 13 = t, 19 = u, 63 = d, ff = u, 18 = s, im = o), frozen as `K1_key.tsv` `67d166a9...cc55c`, with `validate.py` `90f2039b...` hashed.
4. One measure on V (2 Nov 2026).

## Freeze: local only

The convention of pull request #1014 (the freeze manifest must have left the machine before the measure) was **not respected**: the hashes are in local files; their first public appearance is this pull request. A locally frozen protocol, not a verifiable pre-registration.

## Measure (one, 2 Nov 2026)

- Held-out V (m0082-m0083): 46 passages, 542 groups (2 unknown), reference 385 letters, 75 words. **Characters 0.940**; words 0.787 (reported, not decisive). 200 witnesses (values of K1 permuted among its groups, seed 20261102): characters median 0.242, **best 0.338**; words best 0.093. Threshold 0.85 and 0.338 + 0.30 = 0.638: met. Raw output: `MESURE-V-K1.txt`.
- Deviations from the protocol: V48 was marked "COUPE" at transcription by mistake and its exclusion was kept; V01 is cut and excluded; the "ao" of the clear copy is normalised to "ao" (the tilde rule targets abbreviations only).
- Known weak points: "13" is read t (15 times) but also u (4 times), probably two glyphs merged in the transcription; "im" is rendered n three times in A and once in V; "ff" rendered t four times. Values with one attestation (9t, p3, by) are probably misreadings of 94, p5, f8. The group "tj" (V10, V37) is left unknown.
- No human has read the images; the transcriber is a model; the reference is the clear copy, not an independent reading.

## Replay

`python3 -I replay_timor.py` (standard library) checks the six frozen hashes, then runs the frozen `validate.py` on `V.txt` and `V_ref.tsv` with `K1_key.tsv`. It prints (in French, as in the working file): characters 0.940, words 0.787, witnesses best 0.338, "VALIDE". It replays the measure of 2 Nov 2026, including its 200 witnesses; it is not a new measure.

## Files

`K1_key.tsv` (the key), `A.txt` and `V.txt` (transcriptions of the enciphered passages with the clear words before and after), `A_clair.tsv` and `V_ref.tsv` (clear text of each passage from the clear copy; starred lines are restored from context), `decodage-A-V-K1.tsv` (K1 decoding beside the clear text), `MESURE-V-K1.txt`, `validate.py`, `replay_timor.py`, `profile.json`, `SHA256SUMS`. Text only; nothing derived from an image.

## Remaining gaps

- enciphered passages of m0078-m0081 and m0084-m0089 (about 60% of the enciphered pages) are not transcribed - blocker: workable; K1 would decode them mechanically and the clear copy already gives their text, so no new reading would follow.
- no other enciphered letter in this cipher found - blocker: no-key-material; AHU Timor Cx. 1 D. 13, 14, 17, 18 were swept and are in clear; Goa (CU/017, 1702-1708), Macau Cx. 2 and ANRI Jakarta are not checked.

## Escalation

- [x] siblings - the other documents of the Timor box (D. 13, 14, 17, 18) were swept view by view: clear.
- [x] clear-pages - the clear copy (m0091-m0100) and the marginal decipherment (m0073) are the source of the key.
- [n/a] known-keys - no other known key of this correspondent or period in the repository.
- [ ] print - Leitao 1952 and Boxer 1940 not consulted; Cryptiana, Lasry/Biermann and the Schmeh blog not searched site by site.
- [x] key-rebuild - hard-EM per passage on A, hand review, frozen, measured once.
- [n/a] retry - the key was not re-fitted after the single measure, by protocol.

## Next

Transcribe the remaining enciphered pages only if a second reader is available; look for other letters in this cipher without a clear copy (Goa, Macau, Lourenco Lopes), the only ones that could give a new reading; consult Leitao 1952.

Prepared with Claude agents.
