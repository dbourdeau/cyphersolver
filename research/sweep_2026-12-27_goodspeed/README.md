# Goodspeed manuscripts, Chicago, sweep (2026-12-27)

Run by a Claude session (viewing lane, model claude-opus-5-6; MSS 19 to 128 viewed by the coordinating session). State at
06:15: 68 manuscripts, 1133 images; 61 manuscripts on 134 contact sheets in this lane, 21 sheets of
dropped blank pages also checked.

Material: Goodspeed Manuscript Collection, University of Chicago Library: Greek, Armenian, Syriac, Ethiopic and Latin,
7th to 17th century. First nine and last eight images of each (all images of the short ones). `seen.tsv` gives the
image numbers. **Seen means these pages only.**

## Routes

- `https://goodspeed.lib.uchicago.edu` for the descriptions, `https://iiif-server.lib.uchicago.edu` for the images
  (`scripts/gs.py`, `scripts/z.py`), one request every 2 seconds, no 403 or 429.
- 27 Dec 2026, 06:14, on the Munich half of this lane (`research/sweep_2026-12-27_munich_early_2`): the host `api.digitale-sammlungen.de` has no
  robots.txt (404) but refuses the ClaudeBot name with 403. The 225 Munich books were fetched under a browser name before that was
  known; the harvest is stopped, and the Bavarian State Library must be asked for permission before going on. The Goodspeed scripts also
  sent "Mozilla/5.0"; whether the two Chicago hosts refuse the ClaudeBot name was not tested. Check that before any new request to them.

## Finds

None: `candidates.json` is empty.

## Doubtful

- **MS 202 f. 4r** (image 009, `https://iiif-server.lib.uchicago.edu/ark%3A61001%2Fb24n8sx0v587%2F00000009`), five lines,
  about 95 letters, late hand, Greek letters with accents that give no Greek sense. Transcription (β is a u-shaped
  letter and could be υ): `ω πραβλο ρημωμων(?) πραβλε πη | πραβλε πνωθεν πραβλορα | θον εν πραβλο μυστρος(?) πρα|βλο πω
  ρηον αν.λ κται(?) πρη|πωνον ξευτος κραξε πρηξε`. The refrain πραβλο / πραβλε, the intact endings and the use of ρ, π, α
  speak for a jingle, tongue twister or infix jargon and against a letter cipher. Tried by hand: Greek numeral
  reversal, alpha-omega reversal, πραβλο = χριστο: nothing. The library's description says "prayer and notation
  (fol. 4r)"; the prayer is the plain note below. No hit in the repository or on the web.

## Seen and excluded

| Item | What it is |
|---|---|
| MS 130 back board, 137 back pastedown | modern and vulgar Greek notes |
| MS 131 front, 136 ff. 327-329 | Easter tables |
| MS 132 f. 1v, f. 205 | signature flourishes |
| MS 134 f. 3 | list of lucky days |
| MS 202 ff. 338r, 339r | cross with letters; very abbreviated doxology |
| MS 232 ff. 224v, 225v | Greek alphabets and pen trials |
| MS 702 | scribe's exercises, in the library's description |
| MS 879 ff. 109v, 110v; 922 front pastedown; 931 back flyleaf; 938 front leaves; 947 last leaf | abbreviated Greek notes, signature, alphabet, dated notes, a reading rubric |
| MS 948 covers | Cypriot Greek sale and debt notes, damaged, and their offset |
| MS 949 image 8 | page of faded Armenian cursive in ordinary letters, language not determined |
| MS 965 f. 35v (canvas 73); back pastedown (canvas 416) | the "illegible note" of the library's description: faded, not legible on the image; eight lines of clumsy plain Greek |
| MS 138 canvases 155, 175 | margin notes: Greek alphabet; the Trisagion |
| MS 134 canvas 149; 137 page heads; 828 canvases 122, 155, 221 | priest's owner note; short scribal notes; rows of pen strokes, owner note, prayer: plain |
| MS 922 canvas 155 | washed Greek line, illegible |
| MS 947 canvas 105 | writing practice, one Greek prayer sentence repeated over the whole page |
| MS 1054 canvas 151; pastedown | account list with sums in Greek numerals; pen trials and owner notes |
| MS 996 f. 305v; 1040 flyleaves; 951 | Armenian note of 1800/1806; modern price mark; pencil sums |
| MS 251 ff. 91v-92v | Ethiopic list of magical names (in the library's description) |

## What is left

- The inner pages of every manuscript, except the leaves on which the library's descriptions mention notes, prayers,
  drawings or erasures: these were fetched too (`scripts/jobs.sh`, `scripts/more.py`).
