"""Build the twelve individually reviewed 1913 telegram records."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
meta = {r['cota']: r for r in json.loads((HERE / 'metadata.json').read_text(encoding='utf-8'))}
reviews = json.loads((HERE / 'visual_review.json').read_text(encoding='utf-8'))
rows = []
for r in reviews:
    if r['result'] != 'positive':
        continue
    cota = r['cota']
    m = meta[cota]
    sender = m['Remetente']
    url = 'https://casacomum.org/visualizador?cota=' + cota
    place = 'Beja' if 'Beja' in sender else ('Santarém' if 'Santarém' in sender else 'Évora')
    extent = f"All {r['pages']} viewer pages examined, including continuations and reverses. " + r['extent']
    edition = ('Public searches by the Rodrigo José Rodrigues archive, the 09515.007 shelfmark stem, '
               'Costa Cabral, João Maria da Costa, Vilhena, 1913 and the rural congress located archive '
               'descriptions and historical context, but no complete reading of the target numeric passages. '
               'No complete edition of this telegram series was identified; unindexed publications remain a limitation.')
    rows.append({
        'year': 1913, 'date': r['date'],
        'title': f"{sender}, numeric cipher telegram to the Interior Minister, {r['date']}",
        'correspondents': sender + ' → Ministro do Interior, Lisbon',
        'place': place, 'language': 'Portuguese', 'region': 'Portugal', 'period': '1901-1950',
        'shelfmark': 'FMSMB / Casa Comum, Arquivo Rodrigo José Rodrigues, ' + cota,
        'folio_note': extent, 'cls': 'C',
        'status': 'Substantial numeric code groups remain without an accompanying reading in the inspected telegram. No complete published reading was identified in the recorded searches.',
        'why': 'A precisely dated Portuguese governmental telegram with directly visible numeric code passages amid clear text.',
        'importance': 3, 'solvability': 3, 'difficulty': 3,
        'score_note': 'Readable public scans, clear connecting text and related same-office telegrams support comparison; no assigned codebook has been located.',
        'verify': 'Transcribe the numeric groups and compare Interior Ministry and civil-governor codebooks, neighboring telegrams and any separate decipherment files. Check the date figures against the docket where qualified.',
        'access': 'online', 'seen': 'image', 'needs_archive_scan': 'no',
        'source': 'FMSMB / Casa Comum public viewer and item metadata, ' + cota,
        'links': [{'label': 'Original telegram, all pages', 'href': url},
                  {'label': 'Archive cipher search and item metadata', 'href': 'https://casacomum.org/pesqArquivo?termo=cifrado&nResult=100&pag=1'}],
        'vetting': {
            'date': '2026-12-06', 'by': 'dbourdeau with Codex', 'verdict': 'open',
            'seen': {'kind': 'scan', 'where': url, 'extent': extent,
                     'cipher': 'Five-digit numeric groups mixed with clear Portuguese. No continuous or interlinear decipherment of the target groups appears on the inspected pages. ' + r['extent']},
            'prior_art': {
                'decode': 'Public DECODE searches by Costa Cabral and the 1913 Portuguese telegram context did not identify an exact target witness or reading.',
                'tomokiyo': 'Cryptiana searches by Rodrigo José Rodrigues, 1913 and Portuguese governor telegrams found no exact reading of this series.',
                'lasry': 'Searches combining Rodrigues, 1913, cipher and Lasry, and correspondent cipher queries, returned no exact complete reading.',
                'edition': edition, 'literature': edition},
            'key_check': 'No codebook assigned to this specific 1913 governor-to-Interior route was located. The five-digit groups suggest a code vocabulary, but the exact system has not been established or tested. Clear words and repeated groups are research aids, not a decipherment.',
            'duplicates': 'No Casa Comum cota or Rodrigo José Rodrigues 09515.007 witness existed in the catalogue or leads before this pass. The twelve inspected telegrams differ in date, sender, clear clauses or numeric payload; continuation sheets and reverses count together as one case. Porto police wire 09516.022.001 was held for its extensive glosses.',
            'searches': [
                {'query': '"09515.007" tradução decifração; "Rodrigo José Rodrigues" telegramas cifrados', 'result': edition},
                {'query': '"Costa Cabral" "1913" cifra; "João Maria da Costa" cifra decifração; Vilhena Beja 1913 telegrama', 'result': 'Archive descriptions and unrelated historical results; no complete reading of the inspected numeric passages identified.'}]
        }
    })
(HERE / 'candidates.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'{len(rows)} reviewed telegram cases')
