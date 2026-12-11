# Compare decodes of vol 65 p.216 against names printed in clear elsewhere in vol 65 (OCR lines 2918, 3584 area):
# "signora Marianna Simoni - signora Luigia Zappa - signora Caterina Broggi" (p.284) and "Sig. Maria Fraschina Guerri" (p.~386), place Lugano.
import difflib
crib = 'mariannasimoniluigiazappacaterinabroggi' + 'mariafraschina'
for lab, dec in [('v1.0 (figure of record)', 'marianasimoniaseaszappacaterinabro' + 'iaearauareelch'),
                 ('v1.1 (secondary, emended lines 5,7)', 'marianasimoniluigtzappacaterinabro' + 'ggimariafrasch')]:
    sm = difflib.SequenceMatcher(None, dec, crib, autojunk=False)
    m = sum(b.size for b in sm.get_matching_blocks())
    print(f'{lab}: decoded letters {len(dec)}, matched to crib {m}, crib letters {len(crib)}, matched/decoded = {m}/{len(dec)} = {m/len(dec):.3f}')
