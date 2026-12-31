"""Recount paets1675_apr beside the States General clerk's contemporary interlinear decipherment on Fagel's received copy (NA 3.01.18 inv. 385), following PR #4889.

    python3 recount.py           prints strict key-alone, received-gloss-only, and full clear-copy counts
    python3 recount.py --check   verifies every row of clear_words_2026-12-30.tsv against decryption_1675-04-10_received.tsv and NOTES.md
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def main():
    check = '--check' in sys.argv
    rec_rows = [r for r in csv.DictReader(open(HERE / 'decryption_1675-04-10_received.tsv', encoding='utf-8'), delimiter='	') if r['numbers']]
    assert len(rec_rows) == 615, len(rec_rows)

    rec_body = (HERE / 'reading_1675-04-10_received.md').read_text(encoding='utf-8').split('\n## Reading\n', 1)[1]
    rec_words = [w for s in re.findall(r'\*([^*]+)\*', rec_body.replace('**', '')) for w in re.findall(r'\{[^}]*\}|\S+', s)]
    assert len(rec_words) == 615

    notes = (HERE / 'NOTES.md').read_text(encoding='utf-8')
    tbl = notes.split('## The holes', 1)[1].split('\n\n*', 1)[0]
    reg_lines = [l for l in tbl.splitlines() if l.startswith('| 0')]
    assert len(reg_lines) == 57, len(reg_lines)
    reg_by_idx = {}
    for i, l in enumerate(reg_lines, 1):
        place, figs, gives, rd, _ = [c.strip() for c in l.strip('|').split('|')]
        reg_by_idx[str(i)] = (place, figs, gives, rd)

    with open(HERE / 'clear_words_2026-12-30.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='	'))

    n_rec = n_reg = 0
    for r in rows:
        if r['doc'] == '1675-04-10-received':
            idx = int(r['item_n'])
            rr = rec_rows[idx - 1]
            assert rr['side'] == r['place'] and rr['numbers'] == r['figures'], (rr, r)
            assert rr['key output'] == r['key_gives'] and rr['clerk'] == r['clerk_word'], (rr, r)
            assert rec_words[idx - 1] == r['reading_token'], (rec_words[idx - 1], r)
            n_rec += 1
        elif r['doc'] == '1675-04-10':
            place, figs, gives, rd = reg_by_idx[r['item_n']]
            assert (place, figs, gives, rd) == (r['place'], r['figures'], r['key_gives'], r['reading_token']), (r, reg_by_idx[r['item_n']])
            m = re.search(r'received word (\d+)', r['witness_source'])
            assert m, r['witness_source']
            rr = rec_rows[int(m.group(1)) - 1]
            assert rr['clerk'] == r['clerk_word'], (rr['clerk'], r['clerk_word'])
            n_reg += 1
        else:
            raise AssertionError(r['doc'])

    assert n_rec == 4 and n_reg == 55, (n_rec, n_reg)
    # Strict key-alone: register 576/635 (59 holes), received 611/615 (4 holes) => 1187/1250
    reg_strict, reg_tot = 576, 635
    rec_strict, rec_tot = 611, 615
    tot = reg_tot + rec_tot
    strict_tot = reg_strict + rec_strict
    rec_only_tot = reg_strict + (rec_strict + n_rec)
    full_tot = (reg_strict + n_reg) + (rec_strict + n_rec)

    print(f'paets1675_apr strict key-alone: {strict_tot}/{tot} ({strict_tot/tot:.4f}) [register 576/635, received 611/615]')
    print(f'paets1675_apr + received interlinear glosses only: {rec_only_tot}/{tot} ({rec_only_tot/tot:.4f}) [register 576/635, received 615/615]')
    print(f'paets1675_apr + received glosses & register clear-copy match: {full_tot}/{tot} ({full_tot/tot:.4f}) [register 631/635 (4 kept open), received 615/615]')
    if check:
        print('recount --check: ok')


if __name__ == '__main__':
    main()
