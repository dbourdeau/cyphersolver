# Prior Art Audit: SALAMBO Radiogram No. 462, 10 November 1920 (Catalogue #6896)

- **Catalogue check**: Catalogue `#6896` ("Soviet cipher radiogram no. 462, Berlin to Moscow, 10 November 1920") is listed as unsolved in `catalogue.json`.
- **Repository check**: `git grep` across `origin/main:targets/*/profile.json` and live GitHub PR search (`gh pr list -R dbourdeau/cyphersolver --state all --search "6896"`) returned zero existing target folders or PRs for `#6896`.
- **Sibling key**: `targets/chicherin1920no7423/key.json` (SALAMBO Key 79, indicator `79480`, width 25, recovered by `ajbeling`) shares the exact 2-digit SALAMBO keybook prefix `79` in indicator `79593` (`salambo siem dieviat piat diebiat tri`). Applying it unchanged to the 335 surviving cells produces coherent Russian purchasing/telegraphic fragments across the 14 populated columns (`z = +6.52`, `0 / 5,000`).
