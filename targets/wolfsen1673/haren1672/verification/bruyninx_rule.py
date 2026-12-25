"""Règle : nombre 1-24 = lettre de réglage S (a=1 ... z=24, i=j, u=v). Ensuite 28-99 : lettre S + (n-28)//3, en rond sur 24 lettres.
Le réglage vaut jusqu'au prochain nombre 1-24. >=100 : mot du code (codes.tsv)."""
ALPHA = 'abcdefghiklmnopqrstuwxyz'
def decode(tokens, alpha=ALPHA, setting=None):
    out = []
    for t in tokens:
        if not t.isdigit(): out.append(None); continue
        n = int(t)
        if 1 <= n <= 24: setting = n - 1; out.append('')
        elif 28 <= n <= 99 and setting is not None: out.append(alpha[(setting + (n - 28)//3) % 24])
        else: out.append(None)
    return out, setting
