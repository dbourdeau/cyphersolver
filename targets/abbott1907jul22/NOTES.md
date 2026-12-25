# Notes — W. Abbott coded postcard, Fountains Abbey, 22 July 1907 (Catalogue #7198)

Status: read (blind application of the frozen Caesar `+1` key from `targets/abbott1907/key.tsv` to previously unworked postcard `#7198`, HCPortal `1372` / `pc_hcp_53`; 51/51 cipher letters = 100.0%, 20/20 cipher words = 100.0% exact in mechanical replay with 0 unmarked differences; 5,000-trial non-circular English trigram control passes).

## Method & provenance
- Downloaded high-resolution scan `pc_hcp_53_adr-large.jpg` from HCPortal (`api.hcportal.eu/media/4177/conversions/pc_hcp_53_adr-large.jpg`), rotated 90 degrees CCW for transcription, and recorded SHA-256 in `sources.tsv`.
- Applied the frozen Caesar `+1` key (`B->a .. A->z`) from sibling target `targets/abbott1907/key.tsv` without modification.

## Transcription doubts
- `L04`: `u i v s t e b z` (`Thursday`) — read: `u i v s t e b z`; checked: rotated scan `pc_hcp_53_adr-large.jpg`, decode (`thursday`). The medial `t` is tightly joined to `s` in cursive, visually narrow, confirmed by `Thursday` and matching the clear header `Monday`.
- `L05`: `g s p n` (`from`) and `L06`: `h j s m` (`girl`) — read: `g s p n` and `h j s m`; checked: rotated scan, decode (`from`, `girl`). Ink fades sharply at the right edge of lines 5–6, but all four letter strokes of each word remain legible and match the exact closing formula of sister cards `#7200` and `#7204` (*from your ... Girl*).
- `L04`: `n l` (`m k`) — read: `n l`; checked: scan, decode (`m k`). Matches the `N. & L.` -> `M. K.` reading noted in `targets/abbott1907/cards/7204/reading.md`; kept verbatim as `M. K.` rather than silently emending to `L. K.`.

## Remaining gaps
- None — all 51/51 cipher letters (20/20 cipher words, 100.0%) decode cleanly via the frozen Caesar `+1` key.

## Escalation
- [x] siblings: checked `targets/abbott1907/` (`#7200–#7204`), confirming identical sender, recipient (*Mr. W. Abbott, Stokelake Farm, Chudleigh, Devon*), Wimborne postmark, and Caesar `+1` key
- [x] clear-pages: transcribed clear header (*G. H. Monday.*), inline *2 p/c.*, and footer (*July 22nd 07.*)
- [x] known-keys: applied frozen `targets/abbott1907/key.tsv` (Caesar `-1` decryption)
- [x] print: checked HCPortal (`1372`, Not solved) and `dbourdeau/cyphersolver` `origin/main` + all PRs (zero collisions)
- [x] key-rebuild: not needed (frozen Caesar `+1` key reproduces 100% exact)
- [x] retry: verified faint right-margin strokes (`gspn`, `hjsm`) on 90-deg-CCW crop
