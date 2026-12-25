# Check the released Zablocki keys v9.4, v9.6 and v9.6r against the SHA-256 values committed (key withheld) in
# Zenodo 10.5281/zenodo.25448421 v1.0 (20 Dec 2026) and in the RFC 3161-stamped freeze manifests filed there.
# Usage (from this folder): python3 -I scripts/check_v9_6_hashes.py
# AI work (Claude Opus 5.5) for Malcolm McBratney, 25 Dec 2026; no person has checked it by hand. MIT licence.
import hashlib, os, sys
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'key', 'v9_6')
COMMITTED = {
    'key_v9_6.tsv': '0e6d9dd81e2c4c75c7ef5d400d6876ace81318bf797efd339611cea926d8e178',
    'key_v9_6r.tsv': 'beea99610133b55a76304e650e7149883ff2e22892542c367c07d6f5339af8ff',
    'FREEZE_v9_6.txt': '815ffa0351c15c476cf3f03005e2629d0c9372e9501bf173fc6eb74da545bda8',
    'key_v9_4.tsv': '8a71fe83073a4c3fdaf989efc8722019301e2ff883d788acfa7ca0ab6527e1d0',
    'CHANGES_KEY_v9_4.tsv': 'e9f6fe68fa5b30fbd67672e1e8439e28c0e77ce83a59d42d2e60482e6f234ed1',
}
bad = 0
for f, h in COMMITTED.items():
    b = open(os.path.join(HERE, f), 'rb').read(); got = hashlib.sha256(b).hexdigest()
    if got != h and b'\r\n' in b and hashlib.sha256(b.replace(b'\r\n', b'\n')).hexdigest() == h:
        print(f'{f}: MATCH after CRLF -> LF (checkout turned line endings)'); continue
    print(f'{f}: {"MATCH" if got == h else "MISMATCH " + got}'); bad += got != h
print('result:', 'all match' if not bad else f'{bad} mismatch'); sys.exit(1 if bad else 0)
