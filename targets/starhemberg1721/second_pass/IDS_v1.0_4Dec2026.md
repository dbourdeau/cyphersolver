# Starhemberg 1720-21: full Estense record ids and image services (v1.0, 4 Dec 2026)

Source of the full ids: our own enumeration of the Autografoteca Campori, 15 Nov 2026
(our enumeration file `records.csv` (riva step 0, not in git), rows for "Starhemberg (von), Guido"), made from Malcolm's Mac.
No Chrome was needed: the short ids of the NOTES are the first 8 hex digits of these uuids. Each was confirmed by a
plain GET of its IIIF manifest on 4 Dec 2026 (copies in this folder, manifest_<uuid>.json); the manifest label gives the shelfmark.

| letter | record uuid | shelfmark (manifest label) | catalogue date | canvases: image service ids |
|---|---|---|---|---|
| 14 Jun 1721 | 4f2940f8-efe8-423f-add5-bdb1bc9ae895 | Starhemberg (von), Guido, cc. 1-2 | 14-06-1721, Wien | 1r 694c2cb9-4943-4d07-a6e1-be538d72e0a4 (4144 x 5426); 1v dfda7af2-10f8-42a1-bd50-7802e07c7417 (4108 x 5426); 2r 9c634ae5-d6e4-4484-99f3-6f565c098c8a; 2v f16ce67e-6c05-42d5-8d3f-506d6352b918 |
| 21 Dec 1720 | 7667c7b4-5601-4fdd-accd-b7eb68426022 | Starhemberg (von), Guido, cc. 13-14 | 21-12-1720, Wien | 13r 83483d7a-670f-4aa7-ae36-1ff381d3dad0; 13v dc5b2e20-ba5c-4731-99d0-92d68504df58 (4035 x 5345); 14r 5f8ff413-78dc-4cda-837b-ede0d391d2f6; 14v d8e744b1-b615-40c5-b3c8-8caa9a702b08 |
| 31 May 1721 | ab7fcc2d-90cb-4218-be0a-54a04a68f40d | Starhemberg (von), Guido, cc. 17-18 | 31-05-1721, Wien | 17r 8a16aff2-0936-4218-a0d1-3c3fa25087d8 (3916 x 5354); 17v c726eef2-...; 18r c2ae0073-...; 18v ba151f41-... |

Record pages: https://lodovico.medialibrary.it/media/schedadl.aspx?id=<uuid> (format as in targets/augustoni1612; not opened
here: lodovico.medialibrary.it does not answer from this container). Manifests: https://edl-jarvis.cultura.gov.it/meta/iiif/<uuid>/manifest.

The catalogue date 21-12-1720 settles the date of the 21 Dec letter that the NOTES had read only on show-through.

Image route (works by plain GET): <service>/<x,y,w,h>/max/0/default.jpg with w under about 1,800 px (2,000 px wide
regions are refused with 422 "exceeds server image size limit"); the whole page only up to 2072 px wide.
Images used (not in git, not stamped): full-resolution bands of 1r lines 10-21, 1v lines 1-17, 13v lines 1-2, 17r line 3 and the foot gloss.

Other Starhemberg-to-Riva letters in the same file with no cipher tag, not examined for this cipher (NOTES gap): 15 Jan 1721
(cc. 15-16, 325f68c5-9581-4362-ba67-dde5b6e268aa), 14 Jan 1726 (cc. 3-4, French), 13 Mar 1726 (cc. 11-12), 4 Mar 1727 (cc. 25-26 and 27-28), 28 Aug 1727 (cc. 29-30).
