import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
import cyphersolver_bridge as bridge


class BridgeTests(unittest.TestCase):
    def test_trovacor_order_is_independent_of_filename_normalization(self):
        files = [Path('E\u0301change.json'), Path('Exemple.json')]
        ordered = sorted(files, key=bridge.poem_sort_key)
        self.assertEqual(ordered, files[::-1])
        self.assertEqual(bridge.poem_sort_key(files[0]), bridge.poem_sort_key(Path('Échange.json')))

    def test_running_text_flags_and_folio_boundaries(self):
        rows = [
            ('f1r', 'f1r.1', 'P', 'A', '1', 'H', 'A', 1, 0, 'ch @123 qokaiin'),
            ('f1r', 'f1r.2', 'L', 'A', '1', 'H', 'A', 0, 0, 'label'),
            ('f1r', 'f1r.3', 'P', 'A', '1', 'H', 'A', 0, 1, 'y ?'),
            ('f1r', 'f1r.4', 'P', 'A', '1', 'H', 'A', 0, 0, 'o'),
            ('f2r', 'f2r.1', 'P', 'B', '2', 'S', 'A', 0, 0, 'sh'),
            ('f2r', 'f2r.2', 'P', 'B', '2', 'S', 'A', 1, 0, 'e'),
            ('f2r', 'f2r.3', 'P', 'B', '2', 'S', 'A', 0, 0, '?'),
        ]
        lines = bridge.running_lines(rows, str.upper)
        self.assertEqual([x['words'] for x in lines], [['CH', 'QOKAIIN'], ['Y'], ['O'], ['SH'], ['E']])
        self.assertEqual([x['doc'] for x in lines], ['AH', 'AH', 'AH', 'BS', 'BS'])
        self.assertEqual([x['par'] for x in lines], ['v1', 'v1', 'v2', 'v3', 'v4'])

    def test_matched_prefix_preserves_original_boundaries(self):
        source = [dict(doc='d', page='p', par='s', words=['a', 'b']),
                  dict(doc='d', page='p', par='s', words=['c', 'd']),
                  dict(doc='d', page='p', par='t', words=['e'])]
        kept = bridge.native_prefix(source, 3)
        self.assertEqual([x['par'] for x in kept], ['s', 's'])
        self.assertEqual([x['words'] for x in kept], [['a', 'b'], ['c']])
        self.assertEqual(source[1]['words'], ['c', 'd'])
        with self.assertRaises(ValueError):
            bridge.native_prefix(source, 6)
