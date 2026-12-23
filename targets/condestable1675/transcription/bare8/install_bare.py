"""Copy the nine bare letters' settled files, decodes, readings and translations into the target folder.
Usage (from bare/): python3 -I install_bare.py TARGETDIR
A record of how the files were made (22 Dec 2026); its key v8 readings and decodes have since been replaced by those of key v9."""
import re, shutil, sys
T = sys.argv[1]
M = {'B001': ('2411f001', 'Mss/2411 f. 1r-v (vol. 4 images 3 R, 4 L)', 'undated, 1676 (bound at the head of Mss/2411)'),
     'B034': ('2414n034', 'Mss/2414 no. 34 (vol. 7 images 94 R-95 R)', '28 Feb 1675'),
     'B054': ('2409n054', 'Mss/2409 no. 54 (vol. 2 image 84 R)', '1 Feb 1673'),
     'B073': ('2414n073', 'Mss/2414 no. 73 (vol. 7 images 220 R-221 R)', '13 Feb 1675'),
     'B089': ('2414n089', 'Mss/2414 no. 89 (vol. 7 images 274 R-275 R)', '8 May 1675'),
     'B123': ('2409n123', 'Mss/2409 no. 123 (vol. 2 image 195 R)', '1672 (Inventario; the clear close was not transcribed)'),
     'B144': ('2409n144', 'Mss/2409 no. 144 (vol. 2 images 244 R-247 L)', '2 Jan 1675'),
     'B156': ('2409n156', 'Mss/2409 no. 156 (vol. 2 images 274 R-277 R), the duplicate of no. 144', '2 Jan 1675'),
     'B040': ('2410n040', 'Mss/2410 no. 40 (vol. 3 images 123 R-126 R)', '11 Sep 1675')}
eng = open('reading/english.md', encoding='utf-8').read()
E = {m.group(1): m.group(2).strip() for m in re.finditer(r'## (\S+)\n(.*?)(?=\n## |\Z)', eng, re.S)}
for b, (d, where, date) in M.items():
    shutil.copy(f'settled/{b}_cipher_settled.tsv', f'{T}/transcription/{d}_cipher_settled.tsv')
    shutil.copy(f'settled/{b}_decisions.tsv', f'{T}/transcription/{d}_decisions.tsv')
    shutil.copy(f'dec/{b}_keyv8.txt', f'{T}/decryption/{d}_keyv8.txt')
    body = open(f'reading/final/{b}_rw.txt', encoding='utf-8').read()
    readers = 'blind readers W and X (pivot W)' if b == 'B001' else 'blind readers V (seventh round, pivot) and W (eighth round)'
    hdr = (f"# {d}: the Constable of Castile to the Duke of Villahermosa, {date}, {where}, read with key v8\n\n"
           f"Draft reading by an AI agent (Claude Opus 5.5, lead of the eighth Villahermosa round), 22 Dec 2026; no person has checked it.\n"
           f"No decipherment of the time is known for this letter: every word rests on key v8 (`verification/key_v8.tsv`, passed held-out C11).\n"
           f"Transcription: {readers}; their differences settled under `transcription/bare8/SETTLE_RULE_BARE.md` and its addendum (stamped\n"
           f"before any decode), on crops, before decoding (`transcription/{d}_decisions.tsv`); a place the crop did not settle is kept as\n"
           f"a|b and counts as a hole unless both readings give the same value. Decode: `decryption/{d}_keyv8.txt`.\n\n"
           f"Conventions as the other key v8 readings: plain words are spelled by key v8 values alone (checked by `scripts/judge.py`);\n"
           f"«word»[emend: ...] = a word the key does not spell (a hole); [?: ...] = unread (a hole). A word broken at a line end counts\n"
           f"once per half.\n\n## Text\n\n")
    open(f'{T}/reading/{d}_reading_keyv8.md', 'w', encoding='utf-8').write(hdr + body.replace('\n**', '\n\n**'))
    run = open(f'reading/final/{b}_running.txt', encoding='utf-8').read()
    tr = (f"# The Constable of Castile to the Duke of Villahermosa, {date} ({where}): the cipher part\n\n"
          f"Draft by an AI agent (Claude Opus 5.5), 22 Dec 2026, from `reading/{d}_reading_keyv8.md` (key v8; no decipherment of the time\n"
          f"is known). Words with a departure in the reading are given here without their marks and are conjectures; [...] = unread;\n"
          f"words in square brackets in the English are guesses. No person has checked it.\n\n## Spanish (the reading as running text)\n{run}\n"
          f"## English\n{E[d]}\n")
    open(f'{T}/translation/{d}.md', 'w', encoding='utf-8').write(tr)
    print(d)
