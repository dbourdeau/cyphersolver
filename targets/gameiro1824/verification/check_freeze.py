"""Check the freeze manifest freeze/brazil1825_v1.sha256 against the files of this folder. The manifest was written in
the working folder, where all files sat side by side; here PROTOCOL.md is in verification/, the scripts and keys in
scripts/, and the two word lists are fetched by scripts/fetch_lexicon.py. The RFC 3161 reply is checked with
  openssl ts -verify -data freeze/brazil1825_v1.sha256 -in freeze/brazil1825_v1.digicert.tsr -CAfile <roots with DigiCert Trusted Root G4>
(imprint = SHA-256 of the manifest, 015aee5d...cdf09; stamped 9 Dec 2026 08:57:59 GMT).
Run from this folder:  python3 check_freeze.py"""
import hashlib, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
WHERE = {'PROTOCOL.md': HERE / 'PROTOCOL.md'}
man = HERE / 'freeze' / 'brazil1825_v1.sha256'
print('manifest sha256', hashlib.sha256(man.read_bytes()).hexdigest())
for line in man.read_text(encoding='utf-8').splitlines():
    sha, name = line.split(None, 1)
    base = pathlib.PurePosixPath(name).name
    f = WHERE.get(base) or (ROOT / 'scripts' / base if (ROOT / 'scripts' / base).exists()
                            else (ROOT / 'scripts' / name).resolve())
    if not f.exists():
        print(f'{base}: not present (run scripts/fetch_lexicon.py)'); continue
    print(f'{base}:', 'OK' if hashlib.sha256(f.read_bytes()).hexdigest() == sha else 'MISMATCH')
