# Both letters checked blind on screenshots (23 Dec 2026)

Letter A comes first, letter B after it.

## Letter A

Five screenshots of cc. 31r-31v, taken by hand by Brice Dudout in the library's viewer on 22 Dec 2026. No image is in the repository.

| Screenshot | Lines | SHA-256 |
|---|---|---|
| c31r_haut_capture.png | L01-L05 | `554a8dfbc4eb900120826ecac5b490aecc0f656018f82bdc4eca0d56a68f6901` |
| c31r_milieu_capture.png | L06-L16 | `f2271f6197291dacf7d95bc7b968c3b83f74fd69c6e4cf3c5af2d8d07cb54d51` |
| c31r_bas_capture.png | L12-L22 | `a3dd67692e0a4b2a69d2b58657a4fc0bb6298aa28d833d4bfb7259373aa6747f` |
| c31v_haut_capture.png | V01-V11 | `67f266d92d3c11673b48473e94c576999b84880e528a6e9191efed49746c5894` |
| c31v_bas_capture.png | V10-V14 | `ed577302130044b9dd0c5dbca4ea5db0b8c2d4aef9189d39367f6fd15451072a` |

The viewer's banner hides the tops of a few signs in the middle of L06.

## Order of events

1. `PROTOCOL.md` (in French) and `LEGEND.md` hashed on 22 Dec 2026, 23:00 UTC.
2. A fresh Claude reader transcribed 36 line crops by shape: `blind_shapes.txt`, hashed at 23:07 UTC. It had no key, no reading and no question.
3. Only then compared with `transcription_A.txt` of commit efc041d7423: `compare_output.txt` (first token ours, second the blind reader's; F and f are counted apart there, together in the figures of `NOTES.md`).

| File | SHA-256 |
|---|---|
| PROTOCOL.md | `06efbc027c629d351c96623a04d3ef77ecc807dc3e10ca5eb401e4b2015e6360` |
| LEGEND.md | `6e9033a01c6936f9ae063d429b1c65d68c90823e293754c0983b3b76a6803d54` |
| blind_shapes.txt | `1ad56a698dccdb8b7c429f67cdae2e765dc36f46692a0bb47a9503db50cbb5c4` |

The hashes are local, with no outside timestamp. The agent that wrote the protocol and compared the files had seen `key.tsv` and the start of each row of `holes.md`.

## Changed in `transcription_A.txt`

| Line | Before | After | Effect |
|---|---|---|---|
| L02 | `z 4 A g 4 i 8 i` | `z A g z i 8 i` | *serò breve*, hole closed |
| L02 | `D 1 4` | `D P 4` | *molto*, t now on the page |
| L05 | `H S i 8 A` | `H 8 i 8 A` | *havevo*, hole closed |
| L08 | `i 1 '` | `i P` | *et*, hole closed |
| L21 | `g z / L H i o i F L i` | `4 z i F L o i / F L i` | *orechie che*, hole closed |
| V02 | `H z i I:` | `H z I:` | *truarsi* |
| V03 | `F P` | `F i` | *c[h]e*, h supplied |
| V04 | `D i 4` | `D L 4` | *l'ho* |
| V05 | `S 4 o H` | `8 o H` | *vi agiongevo* |
| V08 | `0 4 P : H` | `0 4 P : 4` | *negotio* |

## Seen, not changed in the transcription

- Seven more places where the blind reader has 8 (u) for our S (L02, L14, V02 twice, V03, V06, V07); the reading already takes u there. L01: S or 8 for our 8 (u).
- Other single signs where the blind reader agrees with the reading against our transcription: L01 *questa*, L12 *prima* (no stray sign), L14 *con*, V01 *gran* and *Palavicino*, V07 *advertito* (no stray sign), V08 *nare* and *consulta*, V09 *che*, V10 *tropo*.
- L04, L09, L19: two P for our single tall sign in *espetta*, *tutta*, *espetto*; the reading has tt there.
- L08: two or three signs written over one another after `S H I : 4`; still unread.
- L13, V03, V14: an added sign in the blind file (a thin slash; `:` twice) is a flourish or the reader's own division of dots; nothing depends on it.

## Letter B

Screenshots taken by hand by Brice Dudout in the same viewer on 23 Dec 2026.

| Screenshot | Shows | SHA-256 |
|---|---|---|
| c33r_haut_capture.png | c. 33r, B01-B08 | `a1067620d857a998b97cb8780adff6b1e83e6fc0daa63c550a9d881ec86c660f` |
| c33r_bas_capture.png | c. 33r, B08-B17 and the clear close | `f95482952fcc3a476db7bf7e4165987be49eaf66a8feefd4d1875dcc05376520` |
| c34v_adresse_haut_capture.png | c. 34v, address and seal | `894ecffa770f08a2c51a58907001e8cd770da5133d085132b64c4f3f1036edad` |
| c34v_adresse_bas_capture.png | c. 34v, lower half; below its cut edge, the docket on c. 33v | `4b1856fdef381acef3ed2a11be2c87ad889ac8a8bfbb363512c5caf1a900ea5d` |

The leaf with the address is the last of the four images of the record cc. 33-34, so c. 34v. It has no cipher.

`PROTOCOL_B.md` and `LEGEND_B.md` were hashed on 22 Dec 2026, 23:12 UTC, and `blind_shapes_B.txt` at 23:17 UTC, before `transcription_B.txt` was opened. The reader is another fresh Claude agent.

| File | SHA-256 |
|---|---|
| PROTOCOL_B.md | `76c04afb0ad317c8502105f8d18dbab5d8c01a594aaebef0508b1f90661a487a` |
| LEGEND_B.md | `f7544ccf3294736476e90b33aed0557a02a8239a9321c369fcb074da0af008eb` |
| blind_shapes_B.txt | `ee2f00992498f7bc063b0968ac49702a0e8a98ea8b6a8f944c188ba296386953` |

Changed in `transcription_B.txt`:

| Line | Before | After | Effect |
|---|---|---|---|
| B02 | `# 8 H y H 7 P H` | `# 8 H z H 7 P H` | *quaranta*, r now on the page |
| B04 | `H V o` | `H V 4` | *siamo*, o now on the page |
| B07 | `4 T` | `4 {P_struck_out}` | hole closed |
| B12 | `P S P 8 V` | `P 8 P 8 V` | still no place name |
| B16 | `S i z P :` | `8 i z P :` | *viver di*, u now on the page |
| B16 | `F 4 V ?` | `F 4 z ?` | *[?coregie]*, still a hole |

*comodità* and *vedeti* need no change of sign: the blind reader gives the signs already transcribed, with the hook of d.

Seen, not changed: B05, q for the g of *bello*; B13, i for the L of *ché*; the 25 signs where the reader's hat shapes do not separate D from P.

## Close views

Three more screenshots taken by hand by Brice Dudout on 23 Dec 2026.

| Screenshot | SHA-256 |
|---|---|
| c33r_zoom_droite_B06-B15_capture.png | `d11d4d898baad1ca71daf2711d884e748ac82b2c3b5dbbcd7cf671226dc75902` |
| c31r_zoom_L03-L12_capture.png | `3e38575492be745dffae23b4118629e7ccd4b3e3fd70b5b7e1e50220c69cf3b8` |
| c31r_zoom_gauche_L12-L22_capture.png | `d01828bb9b51106eb296dee916326d57979f4a929d0aeb47c4a52cde9e65fdf1` |

`PROTOCOL_C.md` was hashed on 22 Dec 2026, 23:37 UTC, and `blind_shapes_C.txt` at 23:40 UTC. The reader, a third fresh Claude agent, had ten lines under neutral numbers and the same legend (`LEGEND_B.md`). X01 to X10 are L06, B11, L21, L08, B10, L17, B12, L20, L11, L22.

| File | SHA-256 |
|---|---|
| PROTOCOL_C.md | `732e7d06c3eb43e6f0cac1e4685ce25c092953a4f07916deba935ab3e51c6b72` |
| blind_shapes_C.txt | `498af4dbe3245b743937f53fc293e991b23d7f611eba0be34394af8a2535d587` |

Changed: `transcription_A.txt` L21, `P / I:` to `i P / I:`, *et* written twice over the line end; the reader gives the i as `i?`, almost washed out. Nothing else is closed.
