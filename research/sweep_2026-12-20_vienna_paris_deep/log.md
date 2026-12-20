# Log (20 Dec 2026), Vienna / Paris deep paging
Scripts: ais_walk.py (AIS next-in-Archivplan walk, placeholder test), gal_pager.py (Gallica 600-px cache and 3x4 sheets). Images in scratchpad vp_deep/.

## Unit 1, HHStA StAbt Polen I Kartons 66-74 (Lisola)
- AIS ids 227531..227539 = Polen I 66..74 (66 = 227531, 67 = 227532, 68 = 227533, 69 = 227534, 70 = 227535, 71 = 227536, 72 = 227537, 73 = 227538, 74 = 227539).
- Each Karton record is level "Karton (Faszikel)", no sub-units, no description. getimage.aspx (deid=10, sqnznr=1, klid=9, cookie session) returns the 100x50 "No image available" placeholder for all 9 (about 2,160 bytes; control: AIS 7040827 Tuerkei I 7-4-4 gives a real 600x802 page with the same session and URL). Result: nothing digitised, 0 images paged. Unit closed as not online.

## Unit 2, HHStA StAbt Frankreich Varia 3 and 2
- Method: ais_walk.py follows the "next entry in the Archivplan" link from the first child, fetches getimage sqnznr=1 per item. A digitised item also carries a getimage.aspx thumbnail strip in its detail page; none of these items do.
- Karton 3 = AIS 2569798, first child 3-1 = 4210390. Karton 2 = AIS 3894222, first child 3894223. Results in ais_fv3.jsonl (Karton 3). Items 3-36, 3-41, 3-54 and 3-98 (catalogue 10869-10872) return the placeholder too.
- Karton 3 as of 3-133 (131 items walked): 0 digitised.

## Unit 3, Gallica
- Manifests (openapi.bnf.fr, v3): fr. 15567 btv1b90639282, 207 views; fr. 15568 btv1b9063927n, 242; fr. 4687 btv1b90075058, 139; NAF 6638 btv1b525105423, 233. 821 views in all.
- fr. 3659: no Gallica copy. The BnF notice (archivesetmanuscrits.bnf.fr cc501101, fetched 20 Dec 2026) lists no Gallica ark and the catalogue link of 2737 is fr. 3638, a different volume. Not paged.
- Tomokiyo (henryiii.htm, local copy research/gallica_sweep/src/henryiii.txt) names in fr. 15567: ff. 24, 54 (Matignon Cipher-1), f. 71 (Aubeterre's cipher, partly interlined), f. 113 (interlined), ff. 158, 160, 207 (Hautefort), ff. 162, 194 (Maygnieulx). The view numbers are the modern foliation plus 5 or 6 (view = f. + 6 up to about f. 24, then the labels run on; read the label on the image).
### fr. 15567 (all 207 views seen on 18-image sheets, suspects opened at 1400 px)
- views 29 (f. 24): catalogue 2838, not redone.
- views 60-61 (f. 54 old 64?): full-page numeric cipher, Matignon Cipher-1, one letter on 60 recto and 61 verso. Already worked in targets/matignon1584c1 (decoded, not read, strict share 0.53). Row: duplicate.
- views 77-78: one letter, cipher on f. 71 (lower half) and f. 72 (left page, about 10 lines), partial interlinear words over the first lines. Aubeterre's cipher per Tomokiyo. Row: partly_read.
- view 106 (label 100): about 3 lines of stroke-and-dot signs (about 80 signs) inside a clear letter from Bordeaux, 26 Feb 1584; the marginal note is a clear annotation, not an interlinear. Row: open.
- views 119-120 (f. 113-114, label 113/114): numbered clauses with cipher words, interlinear plain words over most groups. Tomokiyo f. 113. Row: partly_read.
- views 164-170: catalogue 2839, not redone.
- views 200-201 (f. 193-194): letter from Grenoble, 29 Mar 1584, names in cipher with interlinear glosses over the groups (Maygnieulx's cipher per Tomokiyo, f. 194). Row: partly_read.
- Looked at and rejected (clear script only): 53, 142, 159.
- Unit 1 detail: Polen I Karton records 66-74 have no child records ("Verwandte Verzeichnungseinheiten: keine", no "untergeordnete Stufe" link), so there is no tree to move along.
- Unit 2 result: Karton 3 walked in full (3-1 to 3-198, 202 records; 3-20, 3-21 and 3-57 are not in the tree): 0 digitised. Karton 2 walked in full (2-1-1 to 2-12-133, 133 records) plus the single record "Frankreich Varia 2 Nachtraege" (AIS 4249912): 0 digitised. No images exist, so no cipher could be seen; the 4 catalogue rows 10869-10872 stay as they are (cipher by title only). 0 images paged for unit 2; stop rule not reached.
### fr. 15568 (242 views seen; 218, 220, 222, 225, 226 refilled after 502s; views 235-242 not opened, end of volume)
- views 76-77 (f. 69v-70r, label 69/70): letter signed d'Aubeterre, "ce 3 may" (year not read, 1584 volume), about 15 lines of bare sign cipher on f. 69v and 4 lines on f. 70r, with clear words between. Aubeterre's cipher per Tomokiyo (f. 68v in his numbering), key partly reconstructed by him from fr. 15567 f. 71, no reading of this letter. Row: open.
- views 159-160 (ff. 151-152): catalogue 2840. Views 215-218: catalogue 2841. Not redone.
- Rest: clear letters only.
### fr. 4687 (139 views, all seen)
- views 8-10 (ff. 5v-7v, Italian, numeric cipher with marginal notes): already George Lasry's work, targets/paleologue1562 (partly read; 17 code classes). Row: duplicate. View 97-98: catalogue 3995, not redone. Nothing else cipher in the volume.
### NAF 6638 (btv1b525105423, 233 views, all seen)
- Cipher at views 41 and 47-55 only (catalogue 7045 / targets/seure1559); everything else clear letters. No new row.
### Unit 3 other
- fr. 3659: no Gallica copy (catalogue 2737 links fr. 3638). Not paged.
### Result
- candidates.json: 2 open rows (fr. 15568 ff. 69v-70r Aubeterre; fr. 15567 f. 100), 7 closed rows (partly_read x3, duplicate x4). Rows have no catalogue ids (merge assigns). Not run through vet.py (it needs lead ids).
- Resume: nothing left in the brief; fr. 15568 views 235-242 and view 32 uninspected; fr. 15567 f. 100 and fr. 15568 f. 69v-70r need a vetting pass against Tomokiyo's tables.
