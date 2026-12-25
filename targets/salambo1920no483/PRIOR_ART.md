# Prior Art & Anti-Collision Audit

- **Catalogue entry:** #6905 ("Soviet cipher radiogram no. 483, Berlin to Moscow, 13 November 1920", CAW-WBH I.301.8.660, part 7, PDF pp. 40-41, Toruń reception 2707, Berlin relay 110 w 121).
- **Repository check (`origin/main`):** `git grep` across `targets/*/profile.json` and `git ls-tree targets/` confirmed zero existing targets for Cat. #6905, serial 483, or SALAMBO Key 44 (`44500`).
- **GitHub PR check (`dbourdeau/cyphersolver`):** `gh pr list --state all` confirmed zero open or merged PRs for Cat. #6905 or SALAMBO Key 44.
- **First break:** This submission is the first-ever recovery of SALAMBO Key 44 (`width=25`, `25x20 = 500` cells) from ciphertext alone.
