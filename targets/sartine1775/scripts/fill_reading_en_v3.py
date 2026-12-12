"""The English sentence-by-sentence translation for reading_fr_v3.md: exact substitutions on reading_en_lines.md, each
asserted to occur once (the sentences whose French changed with key_v3). Usage, from targets/sartine1775:
python3 -I scripts/fill_reading_en_v3.py reading_en_lines.md reading_en_lines_v3.md"""
import sys
src, out = sys.argv[1:3]
SUBS = [
    ("A literal translation of `reading_fr_v2.md`", "A literal translation of `reading_fr_v3.md`"),
    ("10 Dec 2026; no person has checked it. `reading_en.md` (the earlier paragraph paraphrase) is kept.",
     "10 Dec 2026; no person has checked it. `reading_en.md` (the earlier paragraph paraphrase) is kept.\n"
     "Version of 12 Dec 2026 (v3): the sentences whose French changed with `key/key_v3.tsv` (values from Choiseul's 1762\n"
     "cipher and its period decipherment) are revised, by the same agent model; listed in `scripts/fill_reading_en_v3.py`."),
    ("[677] [521]e the safety", "[677] [bli]e the safety"),
    ("1. I would have written to him [522] even if I had not [304] [119] that he would not",
     "1. I would have written to him myself even if I had not [304] fear{ed} that he would not"),
    ("the princip[482] officers (?) and", "the princip[…] officer[s] and"),
    ("and 434 are unread. \"The principal officers\" and \"sacrifice\" are guesses for the unread groups 482 and 44.*",
     "and 434 are unread. \"The principal officers\" (the cipher spells officier, without s) and \"sacrifice\" are guesses for\n"
     "the unread ending of princip- and the unread group 44.*"),
    ("suspecting us of being [672]ly linked", "suspecting us of being secretly linked"),
    ("had told us of his [672], I might", "had told us of his secret, I might"),
    ("it would be [497] to send you", "it would be impossible to send you"),
    ("The cabinet of Madrid has been hardly penetra[403], and the [482]fifroer (?) of the fleet themselves",
     "The cabinet of Madrid has been impenetrable, and the officer[s] of the fleet themselves"),
    ("\"powers of Europe\";\n\"impossible to send you\"; \"penetrable\"; \"the officers of the fleet\". All unread groups.*",
     "\"powers of Europe\" (unread groups); the\ncipher spells officier, without s (\"the officers of the fleet\").*"),
    ("2. [655] Without reassuring the Dey up to a certain point, which would be hardly prudent,",
     "2. Thus, without reassuring the Dey up to a certain point, which would be imprudent,"),
    ("for [119] of having them [160]e (?) by the", "for fear of seeing them divulged by the"),
    ("courts are [543]ves expressly", "courts are convenves (?) expressly"),
    ("against a project(s) [373] [91]r of them in itself,", "against a project(s) hazardous (p) in itself,"),
    ("a plausible motive [403] to justify", "a plausible motive to justify"),
    ("It is supposed [496] that", "It is supposed here that"),
    ("has [159] generally given rise to", "has fairly generally given rise to"),
    ("labourers, l[358]isiers (?), carpenters", "labourers, l·nuisiers (?) (joiners?), carpenters"),
    ("travail(le)s (?) and [358]merotes (?),", "travail(le)s (?) and numbered (?),"),
    ("I give them to you [522], and", "I give them to you between you and me, and"),
    ("so (?) [319] great an armament", "so great an armament"),
    ("be (p) an untimely [119], or [672] dealings", "be (p) an untimely fear, or secret dealings"),
    ("\"an untimely step (?)\", \"secret dealings\" are guesses.*", "\"une crainte déplacée\", a misplaced fear.*"),
    ("1. [655] Sir, you may detach", "1. Thus, Sir, you may detach"),
    ("to observe the [37]s orders", "to observe the particular (?) orders"),
    ("be employed (?) [345] the time", "be employed pen[ding] the time"),
    ("1. [655] Sir, you will refuse", "1. Thus, Sir, you will refuse"),
    ("unless too (p) decided a refusal", "unless too decided a refusal"),
]
t = open(src, encoding='utf-8').read()
for a, b in SUBS:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(out, 'w', encoding='utf-8', newline='\n').write(t)
print('substitutions done:', len(SUBS), file=sys.stderr)
