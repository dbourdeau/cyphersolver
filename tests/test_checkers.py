"""Unit tests for the docs/ build and checkers: the rules every write-up passes through.

Offline and quick: small fixtures in a temporary folder, no site build, nothing in the repository is written.
Run from the repository root:

    python -m unittest discover tests
"""
import json
import pathlib
import struct
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'docs'))

import _check_catalogue as CC  # noqa: E402
import _check_profile as CP    # noqa: E402
import _check_terms as CT      # noqa: E402
import _check_writeup as CW    # noqa: E402
import _claims as CL           # noqa: E402
import _images as IMG          # noqa: E402
import _manifest as MF         # noqa: E402
import _texts as TX            # noqa: E402


def png(path, w, h):
    """A file with a PNG header of the given size (the size reader looks at the header alone)."""
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + struct.pack('>I', 13) + b'IHDR' + struct.pack('>II', w, h) + b'\x08\x02\x00\x00\x00')


class Manifest(unittest.TestCase):
    """_manifest.py is imported by the build and read as text by the checkers: both views must agree."""

    def test_text_reader_sees_every_page(self):
        pages, images, _ = CW.manifest()
        self.assertEqual(set(pages), {p['slug'] for p in MF.PAGES})
        self.assertEqual({p['slug']: p['st'] for p in MF.PAGES}, pages)

    def test_text_reader_sees_every_image(self):
        _, images, _ = CW.manifest()
        self.assertEqual(set(images), set(MF.IMAGES))
        for slug, has in images.items():
            self.assertEqual(has, MF.IMAGES[slug] is not None, slug)

    def test_slugs_unique_and_complete(self):
        slugs = [p['slug'] for p in MF.PAGES]
        self.assertEqual(len(slugs), len(set(slugs)))
        for p in MF.PAGES:
            for k in ('slug', 'label', 'year', 'y', 'st', 'stt', 'title', 'blurb'):
                self.assertIn(k, p, f'{p.get("slug")}: PAGES entry without {k}')

    def test_lead_images_exist(self):
        for slug, im in MF.IMAGES.items():
            if im: self.assertTrue((ROOT / 'docs' / im[0]).exists(), f'{slug}: {im[0]} is not in docs/')

    def test_titles_reader(self):
        titles = CW.manifest_titles()
        self.assertEqual(set(titles), {p['slug'] for p in MF.PAGES})

    def test_uncommented_drops_unpublished_entries(self):
        s = "    dict(slug='a', st='solved'),\n    # dict(slug='b', st='solved'),\n"
        self.assertNotIn("'b'", CW.uncommented(s))
        self.assertIn("'a'", CW.uncommented(s))


class Notes(unittest.TestCase):
    def test_section(self):
        notes = '# T\n\n## Remaining gaps\nline one\n\n## Escalation\nstep\n'
        self.assertEqual(CW.section(notes, 'Remaining gaps').strip(), 'line one')
        self.assertEqual(CW.section(notes, 'escalation').strip(), 'step')
        self.assertIsNone(CW.section(notes, 'Sources'))


class Integrity(unittest.TestCase):
    def heads(self, body):
        return {'x': ('t', 'h', body)}

    def test_sound_page(self):
        self.assertEqual(CW.integrity_problems('x', self.heads('<main><p>the cipher&rsquo;s key</p></main>')), [])

    def test_unbalanced_tag(self):
        probs = CW.integrity_problems('x', self.heads('<main><table><tr><td>a</td></tr></main>'))
        self.assertTrue(any('unbalanced <table>' in p for p in probs), probs)

    def test_damaged_entity(self):
        probs = CW.integrity_problems('x', self.heads('<main><p>cipher&rsquo;srsquo;s key</p></main>'))
        self.assertTrue(any('damaged character entity' in p for p in probs), probs)

    def test_script_content_is_ignored(self):
        self.assertEqual(CW.integrity_problems('x', self.heads('<main><script>var s="<table>";</script><p>a</p></main>')), [])

    def test_unknown_slug(self):
        self.assertEqual(CW.integrity_problems('nosuchpage', self.heads('<p>a</p>')), [])


class Texts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        (self.dir / 'transcr.txt').write_text('12 34 56', encoding='utf-8')
        (self.dir / 'read.md').write_text('le roi', encoding='utf-8')
        self.profile = {'documents': [{'id': 'A'}],
                        'outcome': {'class': 'read', 'method': 'read with known key',
                                    'texts': [{'doc': 'A', 'transcription': 'transcr.txt', 'decryption': 'read.md'}]}}
        if not TX.needs_texts(self.profile): self.skipTest('fixture profile is not classed as a reading')

    def tearDown(self):
        self.tmp.cleanup()

    def problems(self):
        return TX.texts_problems(self.dir, self.profile)

    def test_complete(self):
        self.assertEqual(self.problems(), [])

    def test_no_texts(self):
        self.profile['outcome']['texts'] = []
        self.assertTrue(any('no outcome.texts' in p for p in self.problems()))

    def test_missing_transcription(self):
        del self.profile['outcome']['texts'][0]['transcription']
        self.assertEqual(self.problems(), ['A: no transcription file'])

    def test_transcription_missing_needs_a_reason_only_for_the_transcription(self):
        t = self.profile['outcome']['texts'][0]
        del t['transcription']; t['transcription_missing'] = 'the leaf is not online'
        self.assertEqual(self.problems(), [])
        del t['decryption']
        self.assertEqual(self.problems(), ['A: no decryption file'])

    def test_file_must_exist(self):
        self.profile['outcome']['texts'][0]['decryption'] = 'gone.md'
        self.assertTrue(any('gone.md does not exist' in p for p in self.problems()))

    def test_uncovered_document(self):
        self.profile['documents'].append({'id': 'B'})
        self.assertTrue(any('documents without texts: B' in p for p in self.problems()))
        self.profile['outcome']['texts'][0]['doc'] = ['A', 'B']
        self.assertEqual(self.problems(), [])

    def test_transcription_is_not_the_reading(self):
        t = self.profile['outcome']['texts'][0]
        t['transcription'] = 'read.md'; t['reading'] = 'read.md'
        self.assertTrue(any('is also the reading' in p for p in self.problems()))

    def test_key_file_when_key_recovered(self):
        self.profile['outcome']['contribution'] = [TX.KEY_WORK[0]]
        self.assertTrue(any('no outcome.key_file' in p for p in self.problems()))
        (self.dir / 'key.tsv').write_text('12\tle', encoding='utf-8')
        self.profile['outcome']['key_file'] = 'key.tsv'
        self.assertEqual(self.problems(), [])

    def test_withheld(self):
        self.profile['outcome']['texts'] = []
        self.profile['outcome']['texts_withheld'] = 'the owner asked'
        self.assertEqual(self.problems(), [])

    def test_not_solved_needs_no_texts(self):
        self.assertFalse(TX.needs_texts({'outcome': {'class': 'attempted, open', 'method': 'not solved'}}))


class Vetting(unittest.TestCase):
    def entry(self):
        long = 'x' * (CC.MIN_TEXT + 5)
        return {'access': 'online',
                'vetting': {'date': '2026-11-01', 'by': 'tester',
                            'seen': {'kind': CC.SEEN_KINDS[0], 'where': long, 'extent': long, 'cipher': long},
                            'prior_art': {k: long for k in CC.PRIOR_ART},
                            'key_check': long, 'duplicates': long, 'verdict': 'open'}}

    def test_passes(self):
        self.assertEqual(CC.vetting_problems(self.entry()), [])

    def test_no_block(self):
        self.assertEqual(CC.vetting_problems({}), ['no "vetting" block'])

    def test_bad_date(self):
        e = self.entry(); e['vetting']['date'] = 'last week'
        self.assertIn('vetting.date is not an ISO date', CC.vetting_problems(e))

    def test_prior_art_all_required(self):
        for k in CC.PRIOR_ART:
            e = self.entry(); e['vetting']['prior_art'][k] = ''
            self.assertIn(f'vetting.prior_art.{k} missing or too short', CC.vetting_problems(e))

    def test_only_open_leads_enter(self):
        for v in CC.VERDICTS:
            e = self.entry(); e['vetting']['verdict'] = v
            self.assertEqual(CC.vetting_problems(e) == [], v == 'open', v)

    def test_not_online_needs_archive_access(self):
        if 'not online' not in CC.SEEN_KINDS: self.skipTest('no "not online" kind')
        e = self.entry(); e['vetting']['seen']['kind'] = 'not online'
        self.assertTrue(CC.vetting_problems(e))
        e['access'] = 'archive'
        self.assertEqual(CC.vetting_problems(e), [])

    def test_key_notes_must_say_something(self):
        e = self.entry(); e['vetting']['key_in_volume'] = 'yes'
        self.assertTrue(any('key_in_volume' in p for p in CC.vetting_problems(e)))


class Measure(unittest.TestCase):
    def measure(self, text, **kw):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / 't.txt'
            f.write_text(text, encoding='utf-8')
            return CP.measure(f, **kw)

    def test_tokens_and_comments(self):
        m = self.measure('# heading\n12 34 12\n== page 2\n56 12\n')
        self.assertEqual((m['tokens'], m['distinct']), (5, 3))
        self.assertEqual(m['separation'], 'spaces')

    def test_ic(self):
        self.assertEqual(self.measure('1 1 1 1')['ic'], 1.0)
        self.assertEqual(self.measure('1 2 3 4')['ic'], 0.0)

    def test_fixed_width_groups(self):
        m = self.measure('123456 78', width=2)
        self.assertEqual(m['tokens'], 4)

    def test_digits_only(self):
        self.assertEqual(self.measure('le 12 roi 34', digits=True)['tokens'], 2)

    def test_letters(self):
        self.assertEqual(self.measure('ab c', letters=True)['tokens'], 3)

    def test_dotted(self):
        self.assertEqual(self.measure('12.34.56 78.90')['separation'], 'dots')


class Images(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        png(self.dir / 'a.png', 640, 480)

    def tearDown(self):
        self.tmp.cleanup()

    def test_size_from_header(self):
        self.assertEqual(tuple(IMG.size(self.dir / 'a.png')), (640, 480))
        self.assertIsNone(IMG.size(self.dir / 'missing.png'))

    def test_annotate_adds_size_once(self):
        once = IMG.annotate('<p><img src="a.png" alt="x"></p>', base=self.dir)
        self.assertIn('width="640" height="480" decoding="async"', once)
        self.assertEqual(IMG.annotate(once, base=self.dir), once)

    def test_annotate_is_undone_by_added(self):
        page = '<p><img src="a.png" alt="x"></p>'
        self.assertEqual(IMG.ADDED.sub('', IMG.annotate(page, base=self.dir)), page)

    def test_remote_and_missing_images_left_alone(self):
        for tag in ('<img src="https://example.org/a.png" alt="">', '<img src="nothere.png" alt="">'):
            self.assertEqual(IMG.annotate(tag, base=self.dir), tag)

    def test_thumb_index_points_at_real_files(self):
        for src, copies in IMG.COPIES.items():
            for w, path in copies.items():
                self.assertTrue((ROOT / 'docs' / path).exists(), f'{path} is listed in thumbs/index.json but missing')


class Terms(unittest.TestCase):
    def test_prose_keeps_line_numbers(self):
        s = '<p>one</p>\n<p>two &amp; three</p>\n<p>four</p>'
        lines = CT.prose(s)
        self.assertEqual(len(lines), 3)
        self.assertIn('two & three', lines[1])


class Ledgers(unittest.TestCase):
    def test_review_ledger_names_real_pages(self):
        ledger = json.loads((ROOT / 'docs' / '_page_sources.json').read_text(encoding='utf-8'))
        for slug, rec in ledger.items():
            self.assertIn('digest', rec, slug)
            self.assertTrue((ROOT / 'docs' / f'{slug}.html').exists(), f'{slug} is in the review ledger but has no page')

    def test_gate_baseline_parses(self):
        f = ROOT / 'docs' / '_audit_baseline.json'
        if f.exists(): json.loads(f.read_text(encoding='utf-8'))


class Claims(unittest.TestCase):
    def test_four_digit_catalogue_numbers(self):
        # catalogue ids passed 999 in Oct 2026; a claim on one must be seen like any other
        self.assertEqual(CL.IN_TITLE.findall('# Catalogue 1245: Sir George Barlow to Thomas Grenville'), ['1245'])
        self.assertEqual(CL.IN_TITLE.findall('# x1576: a letter (catalogue 1566)'), ['1566'])
        self.assertEqual(CL.AT_START.findall('Catalogue 1563 and 450. Two letters.'), ['1563 and 450'])
        self.assertEqual(CL.AT_START.findall('Catalogue 450. A letter.'), ['450'])

    def test_mid_sentence_number_is_not_a_claim(self):
        self.assertEqual(CL.AT_START.findall('then test the key of the other folder (catalogue 1385) as well'), [])


class ProfileShapes(unittest.TestCase):
    """"unknown" is allowed for any field: the checks after the schema must take it, not crash on it."""
    def check(self, mutate):
        src = next(p for p in sorted((ROOT / 'targets').glob('*/profile.json'))
                   if CP.check(p.parent.name, quiet=True)[0] == 'valid')
        prof = json.loads(src.read_text(encoding='utf-8'))
        prof['target'] = 'tmpshape'
        mutate(prof)
        old = CW.TARGETS
        with tempfile.TemporaryDirectory() as tmp:
            (pathlib.Path(tmp) / 'tmpshape').mkdir()
            (pathlib.Path(tmp) / 'tmpshape' / 'profile.json').write_text(json.dumps(prof), encoding='utf-8')
            CW.TARGETS = pathlib.Path(tmp)
            try: return CP.check('tmpshape', quiet=True)
            finally: CW.TARGETS = old

    def test_unknown_length(self):
        def m(p): p['documents'][0]['length'] = 'unknown'
        _, errors, gaps = self.check(m)
        self.assertIn('documents[0].length', gaps)
        self.assertFalse([e for e in errors if 'length' in e])

    def test_unknown_documents(self):
        def m(p): p['documents'] = 'unknown'
        self.assertIn('documents', self.check(m)[2])


class Links(unittest.TestCase):
    def test_anchor_links(self):
        heads = {'a': ('', '', '<a href="b.html#key">k</a> <a href="b.html#gone">g</a> <a href="#top">t</a> <a href="#none">n</a><p id="top">'),
                 'b': ('', '', '<h2 id="key">Key</h2>')}
        old = CW.HERE
        with tempfile.TemporaryDirectory() as tmp:
            for s in heads: (pathlib.Path(tmp) / f'{s}.html').write_text(heads[s][2], encoding='utf-8')
            CW.HERE = pathlib.Path(tmp)
            try: probs = CW.link_problems('a', heads)
            finally: CW.HERE = old
        self.assertEqual(probs, ['links b.html#gone, but that page has no such anchor', 'links #none, but the page has no such id'])


class Corrections(unittest.TestCase):
    """corrections.html keeps the curated log and adds key credits and corrected image checks."""

    def test_entries_and_links(self):
        import _corrections_page as CO
        profiles = {
            'a': {'outcome': {'credits': [
                {'who': 'x', 'role': 'key corrected', 'date': '2026-11-05', 'note': 'code 12 = Rome',
                 'source': 'https://github.com/dbourdeau/cyphersolver/issues/244'},
                {'who': 'x', 'role': 'key corrected', 'date': '2026-11-06', 'published': False},
                {'who': 'y', 'role': 'transcription', 'date': '2026-11-07'}]}},
            'b': {'outcome': {'human_check': {'date': '2026-11-11', 'by': 'Z', 'passage': 'l. 3', 'result': 'corrected',
                                              'note': '28 to 25 (pull request #601)'}}},
            'c': {'outcome': {'human_check': {'date': '2026-11-12', 'by': 'Z', 'passage': 'l. 4', 'result': 'confirmed'}}}}
        E = CO.entries(profiles)
        self.assertEqual([(e['folder'], e['kind']) for e in E], [('b', 'check'), ('a', 'credit')])
        self.assertIn('>issue #244<', CO.link_html(E[1]))
        self.assertIn('/pull/601"', CO.link_html(E[0]))
        self.assertEqual(CO.fmt('2026-11-05'), '5 Nov 2026')
        self.assertEqual(CO.fmt('1903'), '1903')
        self.assertEqual(CO.fmt('1903-13'), '1903-13')
        self.assertIn('&quot;', CO.link_html({'source': 'https://example.test/a"b', 'what': ''}))
        profiles['b']['outcome']['human_check']['note'] = 'Blind check on the image'
        self.assertEqual(CO.entries(profiles)[0]['kind'], 'blind')

    def test_curated_entries_precede_profile_corrections(self):
        from unittest.mock import patch
        import _corrections_page as CO
        profiles = {'a': {'outcome': {'credits': [
            {'who': 'x', 'role': 'key corrected', 'date': '2026-11-25', 'note': 'Published profile note'},
            {'who': 'x', 'role': 'key corrected', 'published': False, 'note': 'Private note'},
        ]}}}
        curated = {'corrections': [{'date': '2026-11-16', 'pages': [], 'what': 'Curated correction',
                                   'reported_by': 'Reporter', 'why': 'Reason'}]}
        with tempfile.TemporaryDirectory() as tmp:
            here = pathlib.Path(tmp)
            (here / 'corrections.json').write_text(json.dumps(curated), encoding='utf-8')
            with patch.object(CO, 'HERE', here):
                self.assertEqual(CO.build_html(profiles=profiles, contrib={}), 1)
            page = (here / 'corrections.html').read_text(encoding='utf-8')
        self.assertLess(page.index('Curated correction'), page.index('Corrections recorded in the profiles'))
        self.assertIn('Published profile note', page)
        self.assertNotIn('Private note', page)


class SuppliedMarkers(unittest.TestCase):
    """research/reading_audit/v2_score.holes: a supplied word is a hole, a one-letter emendation is not."""
    def setUp(self):
        sys.path.insert(0, str(ROOT / 'research' / 'reading_audit')); sys.path.insert(0, str(ROOT / 'docs'))
        import v2_score
        self.h = v2_score.holes

    def test_supplied_word_is_a_hole(self):
        self.assertEqual(self.h('il {+que} vient').split(), ['il', '[?]', 'vient'])
        self.assertEqual(self.h('a {+de la} b').split(), ['a', '[?]', '[?]', 'b'])

    def test_dropped_group_is_not_text(self):
        self.assertEqual(self.h('il {-x} vient').split(), ['il', 'vient'])

    def test_emended_letter_keeps_the_word(self):
        self.assertEqual(self.h('actuellemen{+t} pro{-u}c {+s}se').split(), ['actuellement', 'proc', 'sse'])


class SizedHoles(unittest.TestCase):
    """README Conventions, "Holes are counted by words" (14 Nov 2026): a sized mark is n holes, a bare mark is one."""
    def setUp(self):
        sys.path.insert(0, str(ROOT / 'research' / 'reading_audit')); sys.path.insert(0, str(ROOT / 'docs'))
        import v2_score, v10_relabel
        self.n = lambda s: v2_score.holes(s).count('[?]')
        self.share = v10_relabel.share

    def test_bare_marks_are_one_hole(self):
        for s in ('a [...] b', 'a [?] b', 'a {?} b', 'a […] b', 'a [..1] b', 'a [?100] b', 'a [..] b'):
            self.assertEqual(self.n(s), 1, s)

    def test_sized_marks_count_their_words(self):
        for s, n in (('a [... 4] b', 4), ('a [… 4] b', 4), ('a {... 3} b', 3), ('a [... 1] b', 1), ('a [... 3 words] b', 3),
                     ('a [3 groups] b', 3), ('a [2 unread] b', 2), ('a [?2 groups, 5 letters] b', 2),
                     ('a [name, 9 groups unresolved] b', 9), ('a [... about 6] b', 6)):
            self.assertEqual(self.n(s), n, s)

    def test_letters_signs_and_markers_give_no_size(self):
        for s, n in (('a [?4 letters] b', 1), ('a [2 signs] b', 1), ('a [... 16 figures] b', 1), ('a [l. 12] b', 0),
                     ('a [f. 79v] b', 0), ('a [SUA MAESTA] b', 0)):
            self.assertEqual(self.n(s), n, s)

    def test_share_falls_with_the_size(self):
        words = ' '.join(['mot'] * 95)
        self.assertEqual(self.share(words + ' [...] [...] [...] [...] [...]'), (95, 5, 0))
        self.assertEqual(self.share(words + ' [...] [...] [...] [...] [... 3]'), (95, 7, 0))


class CatalogueClaims(unittest.TestCase):
    """research/SWEEP.md, "Claiming a catalogue entry you did not find": 14 days, 3 live, never over a finder's hold."""
    def setUp(self):
        import datetime, importlib
        sys.path.insert(0, str(ROOT / 'docs'))
        self.c = importlib.import_module('_check_catalogue')
        self.day = datetime.date(2026, 11, 14)
        self.tmp = pathlib.Path(tempfile.mkdtemp()) / 'catalogue.json'
        ents = [{'id': i} for i in range(1, 7)]
        ents[4]['reserved'] = {'by': 'Finder', 'since': '2026-11-10', 'until': '2026-12-10'}
        self.tmp.write_text(json.dumps({'entries': ents}), encoding='utf-8')
        self.old, self.c.CAT = self.c.CAT, self.tmp

    def tearDown(self):
        self.c.CAT = self.old

    def entry(self, n):
        return next(e for e in json.loads(self.tmp.read_text(encoding='utf-8'))['entries'] if e['id'] == n)

    def test_claim_cap_and_finder_priority(self):
        for n in (1, 2, 3):
            self.assertEqual(self.c.claim(n, 'Someone', self.day), 0)
        self.assertEqual(self.entry(1)['reserved'], {'by': 'Someone', 'since': '2026-11-14', 'until': '2026-11-28', 'kind': 'claim'})
        self.assertEqual(self.c.claim(4, 'someone', self.day), 1)      # a fourth
        self.assertEqual(self.c.claim(4, 'Other', self.day), 0)
        self.assertEqual(self.c.claim(5, 'Other', self.day), 1)        # the finder's reservation stands
        self.assertEqual(self.c.claim(1, 'Other', self.day), 1)        # already claimed
        self.assertEqual(self.c.claim(1, '', self.day, release=True), 0)
        self.assertNotIn('reserved', self.entry(1))


class Reservations(unittest.TestCase):
    """research/SWEEP.md, "Reserving a lead": 30 days from the merge, at most 10 live per contributor."""
    def setUp(self):
        import importlib.util, datetime
        p = ROOT / 'research' / 'archive_sweep_2026-10' / 'merge.py'
        spec = importlib.util.spec_from_file_location('sweep_merge', p)
        self.m = importlib.util.module_from_spec(spec); spec.loader.exec_module(self.m)
        self.day = datetime.date(2026, 11, 14)

    def test_stamped(self):
        b, why = self.m.reserve({'reserved': {'by': ' someone '}}, {}, self.day)
        self.assertEqual(b, {'by': 'someone', 'since': '2026-11-14', 'until': '2026-12-14'})

    def test_malformed(self):
        self.assertIsNone(self.m.reserve({'reserved': True}, {}, self.day)[0])

    def test_cap_counts_live_only(self):
        rows = [{'reserved': {'by': 'A', 'until': '2026-12-01'}}] * 10 + [{'reserved': {'by': 'a', 'until': '2026-11-01'}}]
        held = self.m.live_reservations(rows, self.day)
        self.assertEqual(held, {'a': 10})
        self.assertIsNone(self.m.reserve({'reserved': {'by': 'A'}}, held, self.day)[0])
        self.assertIsNotNone(self.m.reserve({'reserved': {'by': 'B'}}, held, self.day)[0])


class OpenAvenues(unittest.TestCase):
    """The "read in part, open avenues" tier (README Conventions, 9 Dec 2026): 40% of words measured in each
    counted document, key evidence from outside the text, cheap escalation steps done; key-rebuild and retry may stay open."""
    STEPS = ('- [x] siblings: R1036-R1042 opened, nothing new\n- [x] clear-pages: none on the records\n'
             '- [x] known-keys: R1024 tried, it fits\n- [x] print: CSP and GL.htm searched, nothing\n'
             '- [ ] key-rebuild: seeded anneal on the open groups still to run\n- [ ] retry: after the rebuild\n')

    def run_case(self, docs, evidence='the key table on f. 3 gives the same values for 40 signs', steps=STEPS):
        texts = [{'doc': f'd{i}', 'state': 'read in part', 'cipher_words': n, 'holes': h} for i, (n, h) in enumerate(docs)]
        prof = {'outcome': {'class': 'read in part', 'key': 'partial', 'fraction_read': 0.85,
                            'fraction_read_method': 'measured', 'texts': texts,
                            'gaps': [{'item': 'groups 42, 57', 'blocker': 'workable'}]}}
        if evidence: prof['outcome']['key_evidence'] = evidence
        notes = ('# tmpoa\n\nStatus: read in part, open avenues\n\n## Remaining gaps\n'
                 '- code groups 42, 57 - blocker: workable; the key rebuild could still give them\n\n'
                 '## Escalation\n' + steps)
        old = CW.TARGETS
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp) / 'tmpoa'
            d.mkdir()
            (d / 'profile.json').write_text(json.dumps(prof), encoding='utf-8')
            (d / 'NOTES.md').write_text(notes, encoding='utf-8')
            CW.TARGETS = pathlib.Path(tmp)
            try:
                return CW.open_avenues_ok('tmpoa'), CW.avenues_or_partial('tmpoa')
            finally: CW.TARGETS = old

    def test_passes_at_85_with_one_document_at_70(self):
        (ok, why), (part, probs, open_b, oa) = self.run_case([(100, 30), (300, 30)])   # 340 of 400 = 85%, d0 at 70%
        self.assertTrue(ok, why)
        self.assertEqual((part, probs, open_b, oa), (True, [], set(), True))

    def test_passes_at_40(self):
        (ok, why), _ = self.run_case([(100, 60)])
        self.assertTrue(ok, why)

    def test_fails_at_39(self):
        (ok, why), (_, _, open_b, oa) = self.run_case([(100, 61)])
        self.assertFalse(ok)
        self.assertTrue(any('40% floor' in w for w in why), why)
        self.assertFalse(oa)
        self.assertIn('workable', open_b)          # reported like any unblocked gap

    def test_fails_with_a_counted_document_at_35(self):
        (ok, why), _ = self.run_case([(100, 65), (900, 50)])   # 885 of 1000 overall, but d0 at 35%
        self.assertFalse(ok)
        self.assertTrue(any('40% floor' in w for w in why), why)

    def test_fails_without_key_evidence(self):
        (ok, why), _ = self.run_case([(100, 10)], evidence=None)
        self.assertFalse(ok)
        self.assertTrue(any('key_evidence' in w for w in why), why)

    def test_fails_with_siblings_untried(self):
        (ok, why), _ = self.run_case([(100, 10)], steps=self.STEPS.replace('- [x] siblings', '- [ ] siblings'))
        self.assertFalse(ok)
        self.assertTrue(any('"siblings"' in w for w in why), why)

    def test_decoded_not_read_document_is_left_out(self):
        (ok, why), _ = self.run_case([(100, 10)])
        self.assertTrue(ok, why)
        rows = CW.open_avenues_counts({'texts': [{'doc': 'a', 'cipher_words': 100, 'holes': 10},
                                                 {'doc': 'b', 'state': 'decoded, not read', 'cipher_words': 100, 'holes': 90}]})
        self.assertEqual(rows[:2], (90, 100))


if __name__ == '__main__':
    unittest.main()
