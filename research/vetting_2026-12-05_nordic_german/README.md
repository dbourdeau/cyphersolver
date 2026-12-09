# Vetting, dbourdeau (2026-12-05)

Run for dbourdeau by a project session on 5 Dec 2026 (Claude Opus 5.5 subagent, batch `nordic_german`), following
`research/VET.md`. Thirteen leads: Danish TKUA despatches (Rigsarkivet), two Swedish items on Alvin, and German items
(MDZ Collectio Camerariana, Gotha via the Digitale Historische Bibliothek). `vet.py --check` prints `result: pass`.
Result: 2 read, 5 partly_read, 6 unvetted, no open.

## Leads

- **3987 Charisius 1659-60 (unit 261383): partly_read.** Image 247 seen at 4454 px: nearly every cipher group is glossed
  by the chancery. The one unglossed piece, image 111 right, is one run of about 12 groups.
- **4015 unit 261375 letter B: unvetted.** Open issue #1193 is working on it (key K3, PR requested). Image 21 seen at 4416 px:
  about 40 lines of bare numbers, no gloss.
- **3946 Moscow 1658 (unit 260610 images 131-132): partly_read.** Code numbers and part of the letter substitution are
  glossed in a period hand. About 10 short lowercase words are left.
- **3947 Hague 1659-60 (unit 260610 images 241-243): partly_read.** Period glosses over and beside the cipher runs on
  image 242. Only short pieces are left.
- **3948 Polen B 1704-05: unvetted.** A series-level lead over 941 images. Paged one in 12: the cipher seen (262319 images
  13, 109) is glossed between the lines. The unglossed despatches the finder reports were not found.
- **3950 Buchwaldt 1660 (unit 261380): partly_read.** Chancery marginal summaries of each passage (image 288) and a
  partial interlinear decipherment (image 263). The verbatim text of about 470 groups is key work for lead 3947's
  system. This one is a judgement call: a reviewer who treats marginal summaries as no decipherment could reopen it.
- **3997 Choiseul to Beylon (Alvin 270080): unvetted.** Alvin is behind an Anubis bot check. Needs Chrome.
- **3998 Gustav III apostilles (Alvin 263720, 568979): unvetted.** Alvin is blocked, so this needs Chrome. Riksarkivet Nolcken
  decipherments not compared.
- **3984 Lyßmann 1649 (Gotha Chart. A 142): unvetted.** The only images are the library's study photographs, which are
  private. The gotha.digital and Kalliope catalogue records are blocked to scripts, so the archive description could not
  be quoted.
- **3985 Johann Friedrich to Brück 1549 (Gotha Chart. A 380): unvetted.** DHB is behind a proof-of-work page. Mentz
  vols 1-3 (archive.org full text) searched: this letter is not cited there.
- **3980 Rusdorf to Camerarius (Clm 10420): read.** Views 7, 13 and 16 are glossed in full. Paged here one view in three.
- **3990 Camerarius to Rusdorf (Clm 10375): read.** View 355: every code and dotted run is glossed.
- **3991 Letters to Camerarius (Clm 10379): partly_read.** View 329 has period glosses and a Latin marginal translation.
  Its keys are published here (pawel1624, casimir1629). Only short runs are unglossed.

## Routes

- Rigsarkivet: `api.rigsarkivet.dk` image and list endpoints (the `ao.py` helper in
  `research/sweep_2026-11-11_tkua_paging/`) work from scripts and give full-size JPEGs of about 4500 px.
- MDZ: the IIIF image API works. The served maximum for these microfilms is about 1300-1400 px per page.
- Blocked to scripts, needing Chrome: alvin-portal.org (Anubis), dhb.thulb.uni-jena.de and gotha.digital
  (mod_repudiator proof-of-work), kalliope-verbund.info (403).
- GitHub search without `gh` (not installed here) ran through the unauthenticated API and hit its rate limit. Every id
  was searched in the end: only #1193 (open) and #1215 name these leads.
- Cryptiana `unsolved.htm` and `GL.htm` were fetched and decoded as cp932. DECODE was searched with `decode_search.py`.

## Left

Chrome pass for 3984, 3985, 3997 and 3998. Full paging of TKUA Polen B 262319 and 261420 for 3948. 4015 follows issue #1193.
