# Vetting, Harumi-Matsuba (2026-12-06)

Run by Harumi-Matsuba with Claude Code (Claude Opus 5.5), following `research/VET.md`, in answer to the invitation in
issue #542. The agent used Chrome through the Claude in Chrome extension for the image site, and scripts for the
searches. One lead. `vet.py --check` prints `result: pass`.

## Leads

- **3997 Choiseul to Beylon (Uppsala, Gustavianska F 525, Alvin 270080): open.** All twenty images 167-186 were seen
  (and 187, blank). They hold five letters numbered 38-42 in plain numbers separated by points, with no gloss, clear
  text or key on any page. Searches of DECODE, Cryptiana, Lasry's list, Geffroy (1867) and the web found no
  decipherment.

## What was looked at

- Alvin's Anubis check passed by itself in Chrome; nothing was clicked to get past it. The record page links to Alvin's
  IIPImage server, which serves each image at full size (3005-6544 px wide). Each image was rendered at 3000 px wide
  and read on screen in halves, at about 1,200 px per page. Single figures, struck groups and one caret insertion
  (image 169) could be read at that size. Image 167 was also read in Alvin's viewer at full size.
- No. 42 (images 185-186) differs from nos. 38-41. Its groups are mostly in 712-819 and a few recur many times
  (743, 812, 813, 816), so it may use another table.

## Routes

- Worked: alvin-portal.org in Chrome (record page, viewer, IIPImage server); archive.org full text of Geffroy, vols I-II;
  cryptiana.web.fc2.com over https; de-crypt.org through `decode_search.py`.
- Blocked: nothing for this lead. For lead 2727 (BnF fr. 3375), Gallica's search returned a Cloudflare block page in
  Chrome twice, and the BnF Archives et manuscrits catalogue returned error pages. That lead was not vetted.

## What is left

- The finder's statement that F 525 and F 527 hold no table was not rechecked (F 525 has 600 images).
- Choiseul's minutes or a key may survive in the Archives diplomatiques (Correspondance politique, Suède, 1768-70).
  They were not searched.

No person checked each image by hand: the reading of the images is the agent's.
