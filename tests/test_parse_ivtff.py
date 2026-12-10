"""Unit test for targets/voynich/parse_ivtff.py: every text-locus position code of IVTFF 2.0.1 (Table 8) is parsed.

Issue #1756 (Youngwoo Yoon): the locator class was [@+*=], so loci coded & ~ / were dropped, among them 270 of the
299 zodiac labels of ZL3b-n.  The sample lines are synthetic except the three f71r labels quoted in the issue.
"""
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'targets' / 'voynich'))

import parse_ivtff  # noqa: E402

SAMPLE = """#=IVTFF Eva- 2.0
<f71r>    <! $Q=I $P=A $L=A $H=1 $I=Z>
<f71r.1,@Cc>    otol.dar.<->okal
<f71r.2,+Cc>    qokeey.dal
<f71r.3,&Lz>    okldam
<f71r.4,&Lz>    oteoaldy
<f71r.5,&Lz>    oteolar
<f71r.6,~Lt>    otal
<f71r.7,/L0>    dary
<f71r.8,*P0>    <%>pchedy.qokal<$>
<f71r.9,=Ls>    sar
<f71r.10,!Lx>   nothing
"""


class ParseIvtff(unittest.TestCase):
    def setUp(self):
        d = tempfile.mkdtemp()
        self.path = pathlib.Path(d) / 'sample.txt'
        self.path.write_text(SAMPLE, encoding='utf-8')
        self.rows = parse_ivtff.parse(self.path)
        self.by_id = {r[1]: r for r in self.rows}

    def test_all_text_position_codes_kept(self):
        self.assertEqual(sorted(self.by_id, key=lambda s: int(s.split('.')[1])),
                         [f'f71r.{i}' for i in range(1, 10)])

    def test_blank_locus_skipped(self):
        self.assertNotIn('f71r.10', self.by_id)

    def test_zodiac_labels_from_issue(self):
        self.assertEqual([self.by_id[f'f71r.{i}'][9] for i in (3, 4, 5)], ['okldam', 'oteoaldy', 'oteolar'])
        self.assertEqual({self.by_id[f'f71r.{i}'][2] for i in (3, 4, 5, 6, 7)}, {'L'})

    def test_paragraph_row_unchanged(self):
        r = self.by_id['f71r.8']
        self.assertEqual((r[2], r[3], r[7], r[8], r[9]), ('P', 'A', 1, 1, 'pchedy qokal'))
        self.assertEqual(self.by_id['f71r.1'][9], 'otol dar okal')


if __name__ == '__main__':
    unittest.main()
