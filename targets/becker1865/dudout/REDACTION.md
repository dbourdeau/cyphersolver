# Redaction of 4 Dec 2026

The volunteer photographer has not yet agreed to be named (NOTES.md, "Source and images"). On review of the pull
request his name and initial were replaced by "a volunteer" in four files of this folder, and the pointer credit and
contributor entry were left out. The replacement changes the text of three hashed files, so their hashes no longer
match the lines kept in `PREREG.sha256` and `sign_check_0112/REGLE-SELECTION-v2.sha256`. Those lines are the hashes
of the files as the author committed them (pull request #1108, commit 6d5e2bf1b9) and are kept as they were. The
original SHA-256 values, before the replacement:

    6e873b48593a123d373ab5381b9fcddddc6f2dfe95a5dc8ec08337a674e03724  dudout/PREREG.md
    6fc0ca4ab826ddf18fe266ed9542045a403a460ceeb900f26080511e34c8adbf  dudout/sign_check_0112/REGLE-SELECTION.md
    1d7bccce8a3b237278d49dae121ac6524be1d2be834b8e833cb5da685ba9ae17  dudout/sign_check_0112/scripts/make_planche.py

Only the photographer's name (one phrase per place) differs; nothing else in these files was touched. If he agrees to
be credited, restore the original files from the pull request commit and add him to `contributors.json`.
