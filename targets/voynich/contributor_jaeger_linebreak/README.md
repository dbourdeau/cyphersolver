# Voynich: Cyphersolver reproduction of the line-break control

`cyphersolver_bridge.py` runs the note's estimator on ZL3b and IT2a parsed by Cyphersolver. It also compares the same 34,774 TrovaCor tokens in their native verse lines and in the Cyphersolver ZL line/paragraph layout. `cyphersolver_bridge.json` is the recorded output. No source texts or images are included in this archive.

## Run with Python 3

1. Extract the data ZIP for Andreas Jäger, *Verse Lines Also End the Word-Boundary Link*, reserved DOI `10.5281/zenodo.24963905`. Use its `voynich_verse_lines` directory as `NOTE_ROOT` (contains `code/gp.py` and `code/vms.py`). The following commands fetch only the two inputs needed from `code/00_daten.sh`; the bridge verifies both SHA-256 digests.

   ```sh
   mkdir -p "$NOTE_ROOT/daten/voynich"
   curl -fL https://voynich.nu/data/ZL3b-n.txt -o "$NOTE_ROOT/daten/voynich/ZL3b-n.txt"
   curl -fL https://voynich.nu/data/IT2a-n.txt -o "$NOTE_ROOT/daten/voynich/IT2a-n.txt"
   ```

2. Check out the pinned repositories in new local directories:

   ```sh
   git clone https://github.com/dbourdeau/cyphersolver.git
   git -C cyphersolver checkout --detach e465aaab14b8d4f294e6f8f02f7473be07dfeb6c
   git clone https://github.com/Loicdelanghe/TrovaCor.git
   git -C TrovaCor checkout --detach ee78313b8b7793c4e2974d1f8e5fd6fda876059b
   ```

3. From the directory with this script and the two checkouts, run:

   ```sh
   python3 -B cyphersolver_bridge.py cyphersolver/targets/voynich "$NOTE_ROOT" TrovaCor/data
   ```

`innen_jenseits` is within-line mutual information above the positional shuffle mean (bits); `umbruch_jenseits` is the corresponding excess across line breaks inside a paragraph. `verhaeltnis` is the ratio of the two, across divided by within. The follow-up reports point estimates, without the note's half-sample intervals. Poem filenames are sorted after Unicode NFC normalization to reproduce the same prefix on different filesystems. This does not change the poems' texts.

Contributor: Andreas Jäger. For context and interpretation, see the issue draft and the preprint.
