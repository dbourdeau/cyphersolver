# eugenie1859/apples: Jimmy Apples' decipherment of code E (issue #1157), as published

Imported 2 Dec 2026 (decision by Daniel Bourdeau, 2 Dec 2026) beside George Lasry's files, as a record of a second,
independent decipherment; nothing of Lasry's is replaced or changed.

- Source: https://github.com/Jcode1956/1859-Napoleon-Code-E, commit d3cc75b535ed3d6fffe95f3db59e8fbcb3471ea9 (HEAD of `main`
  on 2 Dec 2026). The repository has two commits, both dated 15 Oct 2026 (+1100): 7c2b4de "Add code E transcription, key and
  checker" (11:52) and d3cc75b "Add paper" (12:08). Commit dates are set by the committer and are not proof of publication.
- Files copied unchanged: `README.md`, `transcription.txt`, `key.tsv`, `check.py`, `expected_output.txt`,
  `Breaking_Code_E_1859_Napoleon_III.pdf`. Licence: CC0 1.0 (the repository README, "Licence"); the issue says "The full texts
  may be shown in full (CC0)".
- Author: the repository README says "Anonymous, with the help of GPT 6 Astra and a little bit of help from Opus 5.5"; issue
  #1157 (GitHub account Jcode1956, 2 Dec 2026) asks for the credit "Jimmy Apples, with the help of GPT 6 Astra and a little bit
  of help from Opus 5.5".
- `check.py` was read, not run, by the project (a script from outside the repository). Its figures below are the
  contributor's, from `expected_output.txt`: 422 of 447 coded text tokens read (94.4%), 22 distinct unread groups, key of 232
  groups (68 confirmed, 149 probable, 15 tentative), 0 alphabetical-order violations.
- The repository output and the issue text differ at f. 17r: `expected_output.txt` reads "NOUS ESP ÈRE ONS UNE MAIN SUR CHI E
  SE", the issue "Nous espérons [1325] [751] sur la Chiese", and 1325 and 751 are not in the issue's list of unread groups.

See `../NOTES.md`, "Prior art: Jimmy Apples' decipherment".
