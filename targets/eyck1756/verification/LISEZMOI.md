# About these files

One protocol covers two lots: B (Paris 20, 1761, folder `preysing1762`) and A (Paris 15, April 1756, folder `eyck1756`). Each folder holds the files of its own lot; the lists of hashes (`GEL-*.txt`) name those of both. Hashes are local: nobody outside can check the order of events from them.
One local path was masked in `consignes/commun.md`; the hash in `GEL-1-protocole.txt` is that of the original (sha256 056679564350ef213ac1e9334ea7bd363ec9fdf99ec6a3ea38e370bb2bb012b0).
Order: GEL-1 protocol, GEL-2 copies, GEL-3 and 3b before the sharing out of the clear text, GEL-4 before the measures, GEL-5 results, GEL-6 final keys. `outils/cle_commune.py` was written after GEL-3 and hashed in GEL-4, before any score. `ordre.py`, `applique.py` and `sortie.py` came after the scores.
