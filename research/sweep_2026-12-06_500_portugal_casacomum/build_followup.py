"""Prepare seven further cases from the second complete viewer pass."""
import copy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
meta = {r['cota']: r for r in json.loads((HERE / 'metadata.json').read_text(encoding='utf-8'))}
reviews = json.loads((HERE / 'visual_review_followup.json').read_text(encoding='utf-8'))
template = json.loads((HERE / 'candidates.json').read_text(encoding='utf-8'))[0]
rows = []
for review in reviews:
    if review['result'] != 'positive':
        continue
    cota = review['cota']
    m = meta[cota]
    row = copy.deepcopy(template)
    url = 'https://casacomum.org/visualizador?cota=' + cota
    year = int(review['date'][-4:])
    archive = m['Arquivo']
    sender = m['Remetente']
    recipient = m['Destinatário']
    if cota == '10430.089':
        sender = 'António Pereira Cardoso, for the Direcção dos Serviços e Negócios Indígenas'
        recipient = 'Administração Bafatá'
    extent = f"All {review['pages']} public viewer images examined. " + review['extent']
    row.update(year=year, date=review['date'],
               title=f"{sender}, numeric cipher {'letter' if cota == '07218.135' else 'telegram'}, {review['date']}",
               correspondents=sender + ' → ' + recipient,
               place='Paris' if cota == '07218.135' else ('Lisbon → Paris' if cota == '06748.140' else 'Portuguese Guinea'),
               region='Portugal' if year in (1911, 1921) else 'Other',
               shelfmark='FMSMB / Casa Comum, ' + archive + ', ' + cota,
               folio_note=extent,
               status='Substantial numeric passages remain without an accompanying reading on the inspected original. No complete published reading was identified in the recorded searches.',
               why='A precisely identified original with substantial visible numerical substitutions and no accompanying continuous reading.',
               score_note='Public manuscript or typescript images supply the cipher; the exact code vocabulary is not identified.',
               verify='Transcribe all groups and compare same-office or family codebooks, other correspondence, editions and separately filed decipherments. Treat forwarded or repeated texts as the same message.',
               source='FMSMB / Casa Comum public viewer and item metadata, ' + cota,
               links=[{'label': 'Original packet, all pages', 'href': url}])
    pa = {
        'decode': 'Public searches by the named correspondent and cipher context, including DECODE-targeted queries, found no exact complete reading of this witness.',
        'tomokiyo': 'Cryptiana and Satoru-targeted correspondent searches found no reading matching this date and archival witness.',
        'lasry': 'Searches combining the correspondent, cipher, Lasry and HistoCrypt found no exact complete reading.',
        'edition': 'Exact cota, correspondent and date searches located the FMSMB record but no published decipherment of the visible groups. No complete edition of these Guinea cipher telegrams was identified.',
        'literature': 'Guinea administrative correspondence and Jorge Caroço cipher searches did not identify a scholarly reading of this exact packet. Unindexed publications and separate archival counterparts remain possible.'}
    key = 'No codebook assigned to the exact administrative route and date was located. Four- and five-digit groups appear amid clear Portuguese. No compatible key has been established or tested; the originals have no continuous reading.'
    if cota == '07218.135':
        pa['edition'] = 'Oliveira Marques’s Correspondência política de Afonso Costa covers 1896–1910, before this 1921 family letter. Public searches found no later edition reading its numeric passages. The entire 364-page parliamentary Afonso Costa PDF was searched in memory for cipher terminology and the exact date/cota; no matching reading appeared.'
        pa['literature'] = 'Exact date, Maria Emília, cota and Afonso Costa cipher searches found the archive description, without an independent complete reading. A separate 21 June 1920 Costa-to-Almeida telegram has an attached decoding at Museu da Presidência, CX435/0006; it is a different date, recipient and political subject.'
        key = 'The letter calls the quoted incoming telegram nossa cifra. No corresponding family or business codebook was found. The Museu da Presidência’s decoded 21 June 1920 political telegram may help compare systems, but no relationship to this private 1921 vocabulary is established. No continuous reading appears across the six manuscript pages.'
        row['links'].append({'label': 'Parliamentary Afonso Costa study searched', 'href': 'https://www.parlamento.pt/ArquivoDocumentacao/Documents/AfonsoCosta.pdf'})
        row['links'].append({'label': 'Separate decoded 1920 political telegram', 'href': 'https://www.arquivo.museu.presidencia.pt/details?id=135499'})
    if cota == '06748.140':
        pa['edition'] = 'Exact date/cota and Bernardino Machado telegram searches found the archive item without a reading. The published Machado–Leite de Vasconcelos correspondence concerns a different recipient, not this Paris legation route.'
        pa['literature'] = 'Bernardino Machado cipher queries and public DECODE, Cryptiana and Lasry searches did not identify this 25 May 1911 telegram as a solved witness. A diplomatic letterbook or separate ministry decipherment could still supply a counterpart.'
        key = 'Nineteen five-digit groups occupy the body. No Foreign Ministry codebook demonstrably assigned to this May 1911 Paris route was identified or tested. No gloss or reading appears on either side.'
    row['vetting'] = {
        'date': '2026-12-07', 'by': 'dbourdeau with Codex', 'verdict': 'open',
        'seen': {'kind': 'scan', 'where': url, 'extent': extent,
                 'cipher': review['extent']},
        'prior_art': pa, 'key_check': key,
        'duplicates': 'Checked catalogue and leads for the exact cota, archive, sender and date. These cotas were absent before this pass. The 1913 governor telegrams already admitted are separate. Guinea packet dates and payloads differ; the original and repeated January 1935 transmission are grouped in one case. All passages within the 1921 Costa letter are grouped, including its quoted incoming wire.',
        'searches': [
            {'query': cota + ' ' + sender + ' cipher decifração', 'result': pa['edition']},
            {'query': sender + ' DECODE Cryptiana Lasry HistoCrypt cifra', 'result': pa['literature']}]
    }
    rows.append(row)
(HERE / 'candidates_followup.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(len(rows), 'further reviewed cases')
