#!/usr/bin/env python3
"""Extrait une fiche texte par unité depuis les fichiers de Daniel (d8ac608093), sans rien coder.

usage : python3 -I fiches.py <src> <units.json> <dossier_sortie>
<src> contient chains_all.json, keys_eye/REPORT.md et ke/<unité>.json (copie de targets/ljs51corpus/keys_eye/*.json).
"""
import json, os, re, sys

src, units_path, out = sys.argv[1:4]
chains = {x['chain_id']: x for x in json.load(open(os.path.join(src, 'chains_all.json'), encoding='utf-8'))}
rows = {}
for l in open(os.path.join(src, 'keys_eye', 'REPORT.md'), encoding='utf-8'):
    if l.startswith('| ') and not l.startswith('| chain') and not l.startswith('|---'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if re.match(r'^\d+[rv]\.', c[0]) and len(c) >= 9:
            rows[c[0]] = l.strip()
units = json.load(open(units_path))
PARTS = {'20r.8+47r.1': ['20r.8', '47r.1'], '46v.11+13r.1': ['46v.11', '13r.1']}
KE_FIELDS = ['label', 'status', 'system', 'rule', 'signs', 'letters', 'measures', 'verdict', 'notes',
             'fit_against_record_wording']
REC_FIELDS = ['style', 'red_gloss', 'technique_note', 'notes', 'fit_check', 'answered']


def ref_style(style):
    m = re.search(r'(?:as|of) (?:chain )?(\d+[rv]\.\d+)', style or '')
    if m and m.group(1) in chains:
        return m.group(1), chains[m.group(1)].get('style')
    return None


os.makedirs(out, exist_ok=True)
for u in units:
    lines = [f'# UNITÉ {u}', '']
    for cid in PARTS.get(u, [u]):
        r = chains[cid]
        lines.append(f'## Record chains_all.json : {cid}')
        for f in REC_FIELDS:
            lines.append(f'- {f}: {json.dumps(r.get(f), ensure_ascii=False)}')
        pt = r.get('plaintext')
        if isinstance(pt, dict):
            lines.append(f"- plaintext.text: {json.dumps(pt.get('text'), ensure_ascii=False)}")
        rs = ref_style(r.get('style'))
        if rs:
            lines.append(f'- style de la chaîne citée {rs[0]}: {json.dumps(rs[1], ensure_ascii=False)}')
        lines.append('')
    lines.append('## Ligne keys_eye/REPORT.md')
    lines.append(rows.get(u, '(aucune)'))
    lines.append('')
    kp = os.path.join(src, 'ke', u + '.json')
    if os.path.exists(kp):
        k = json.load(open(kp, encoding='utf-8'))
        lines.append(f'## keys_eye/{u}.json (extraits)')
        for f in KE_FIELDS:
            if f in k:
                lines.append(f'- {f}: {json.dumps(k[f], ensure_ascii=False)}')
    open(os.path.join(out, u + '.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(len(units), 'fiches écrites dans', out)
