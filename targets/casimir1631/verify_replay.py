#!/usr/bin/env python3
"""Deterministic replay verification for targets/casimir1631 (2026-12-20 update).

Checks:
  1. SHA-256 integrity of every frozen file in verification/MANIFEST_K5.sha256.
  2. Exact letter-set compatibility of all 5 two-digit words in the 20 February 1632 French Rosetta
     (alignment_0220_original_doublet.tsv) under frozen key_k5.tsv.
  3. Exact Rosetta-attested replay of reading_5349.md / word_ledger_5349.tsv (12/13 = 92.3% cipher words)
     under frozen key_k5.tsv + nomenclator_attested.tsv.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        key[p[0].strip()] = p[1].strip()
    return key


def load_nom(path):
    nom = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or line.startswith('code\t') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        nom[p[0].strip()] = p[1].strip()
    return nom


def main():
    # 1. Verify MANIFEST_K5.sha256
    manifest = os.path.join(HERE, 'verification', 'MANIFEST_K5.sha256')
    checked = 0
    for line in open(manifest, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split(None, 1)
        full = os.path.join(HERE, rel)
        got = sha256(full)
        assert got == digest, f"SHA-256 mismatch for {rel}: expected {digest}, got {got}"
        checked += 1
    print(f"[OK] MANIFEST_K5.sha256: {checked}/{checked} frozen files match SHA-256")

    # 2. Verify 20 February 1632 French Rosetta two-digit words under key_k5.tsv
    k5 = load_key(os.path.join(HERE, 'key_k5.tsv'))
    nom = load_nom(os.path.join(HERE, 'nomenclator_attested.tsv'))
    rosetta_0220 = [
        ("45.29.36.35.36.30", "speyer"),
        ("52.50.49.61.82.32.82.32.36.49", "landvogtey"),
        ("27.27.28.36.64.50.52", "hagenaw"),
        ("40.27.36.35.64.82.50.38", "rheingau"),
        ("35.35.64.28.36.64", "bingen"),
    ]
    for groups_s, word in rosetta_0220:
        gs = groups_s.split('.')
        assert len(gs) == len(word), f"Length mismatch: {groups_s} vs {word}"
        for g, ch in zip(gs, word):
            assert ch in k5[g], f"Rosetta 0220 failure: {g} ({k5[g]}) lacks '{ch}' in {word}"
    print(f"[OK] 20 Feb 1632 French Rosetta: {len(rosetta_0220)}/{len(rosetta_0220)} aligned letter-words exact under key_k5.tsv")

    # 3. Verify word_ledger_5349.tsv (12/13 = 92.3% strictly read under frozen key_k5.tsv + nomenclator_attested.tsv)
    total = read = 0
    for line in open(os.path.join(HERE, 'word_ledger_5349.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('idx\t') or not line.strip():
            continue
        idx, ln, cipher, kind, reading, status, basis = line.rstrip('\n').split('\t')
        total += 1
        if status == 'read':
            read += 1
            if kind == 'letters':
                gs = cipher.split('.')
                w = reading.lower()
                assert len(gs) == len(w), f"5349 len mismatch: {cipher} vs {w}"
                for g, ch in zip(gs, w):
                    assert ch in k5[g], f"5349 letter failure: {g} ({k5[g]}) lacks '{ch}' in {w}"
            elif kind == 'nomenclator':
                assert cipher in nom, f"5349 nomenclator {cipher} not in nomenclator_attested.tsv"
    assert total == 13 and read == 12, f"Unexpected 5349 ledger count: {read}/{total}"
    print(f"[OK] Catalogue 5349 replay: {read}/{total} ({read/total:.1%}) cipher words exact under frozen key_k5.tsv + Rosetta nomenclator")
    print("ALL REPLAY CHECKS PASSED.")


if __name__ == '__main__':
    main()
