"""Merge the archive sweeps' candidates.json files into research/leads.json (not catalogue.json).

    python research/archive_sweep_2026-10/merge.py            # dry run: report what would be added
    python research/archive_sweep_2026-10/merge.py --write    # append to research/leads.json

Sweep rows are leads, not catalogue entries: a lead reaches catalogue.json only through the vetting gate
(python docs/_check_catalogue.py --promote <id>; README Conventions, "Catalogue vetting bar"). This script never
writes catalogue.json. Each sweep folder's candidates.json follows BRIEF.md. Rows are checked for the required
fields and allowed vocabularies, dropped if their shelfmark or a DECODE id is already in catalogue.json or
research/leads.json, given the next free ids (shared with the catalogue),
and tagged counted / scored "sweep". A row with needs_archive_scan "yes" becomes access "archive" (the site's
"needs archive scans" pill). merged.json records which sweep row became which id.

A row may carry "reserved": {"by": "<name or handle>"}: its finder asks to try the decipherment first (SWEEP.md,
"Reserving a lead"). The merge stamps "since" (the day of the merge) and "until" (30 days later). A contributor
holds at most 10 live reservations over leads.json and catalogue.json; a row past that is merged unreserved.
"""
import datetime, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SWEEPS = ['sweep_2027-01-02_hebrew_wide', 'sweep_2027-01-01_lilly_archives_iu', 'sweep_2027-01-02_bnf_nevers', 'sweep_2026-12-31_armenian', 'sweep_2026-12-31_geniza_text', 'sweep_2026-12-31_samaritan', 'sweep_2026-12-31_south_slavic', 'sweep_2026-12-31_syriac', 'vetting_2026-12-30_bnf_arabe', 'sweep_2026-12-29_ethiopic_deep', 'issue_leads_2026-12-29_round48', 'nara_t1022_14rolls_2026-12-29', 'iceland_ib45_lead_2026-12-28', 'sweep_2026-12-29_korea_bryceadams', 'issue_leads_2026-12-29_ia_printed', 'sweep_2026-12-29_australia_bryceadams', 'issue_leads_2026-12-29_journal1899', 'french_papers_2026-12-29', 'issue_leads_2026-12-29_barblat5713', 'issue_leads_2026-12-28_infantado1650', 'voynich_byproducts_2026-12-27', 'sweep_2026-12-27_held_recheck', 'sweep_2026-12-27_ahsedena_4815', 'sweep_2026-12-27_coptic', 'dudout_leads_2026-12-27_tamis', 'sweep_2026-12-27_us_newspapers', 'sweep_2026-12-27_bnf_greek_early', 'sweep_2026-12-27_amulets_slates_graffiti', 'sweep_2026-12-27_ancient_ciphers', 'sweep_2026-12-27_bl_catalogue', 'sweep_2026-12-27_bodleian_munich_greek', 'sweep_2026-12-27_bodleian_bl_greek', 'sweep_2026-12-27_central_east_asia', 'sweep_2026-12-27_genizah_accounts', 'sweep_2026-12-27_genizah_bodl_e94', 'sweep_2026-12-27_greek_catalogues', 'sweep_2026-12-27_italy_early', 'sweep_2026-12-27_karlsruhe_reichenau', 'sweep_2026-12-27_munich_early_2', 'sweep_2026-12-27_objects', 'sweep_2026-12-27_print_scan', 'sweep_2026-12-27_runes_ogham_eastern', 'sweep_2026-12-27_sinai_microfilm', 'sweep_2026-12-27_slavic_georgian_byzantine', 'sweep_2026-12-27_unread_in_print', 'sweep_2026-12-27_unread_in_print_2', 'sweep_2026-12-27_vatican_greek', 'sweep_2026-12-27_bne_coforfe_issue4437', 'sweep_2026-12-26_stgallen_bern_karlsruhe', 'sweep_2026-12-26_spanish_charters_early', 'sweep_2026-12-26_vatican_munich_inner', 'sweep_2026-12-26_bischoff_unread', 'sweep_2026-12-26_vatican_early', 'sweep_2026-12-26_munich_early', 'sweep_2026-12-26_echo_de_paris', 'sweep_2026-12-26_einsiedeln', 'sweep_2026-12-26_us_springfield', 'dudout_leads_2026-12-25_issue3966', 'sweep_2026-12-25_bnf_latin_pilot', 'sweep_2026-12-24_ww1ciphers', 'sweep_2026-12-24_whaling_logbooks', 'sweep_2026-12-24_hua215_portroyal', 'sweep_2026-12-24_penn_ljs455', 'sweep_2026-12-22_medieval_six', 'issue_leads_2026-12-21_law1767', 'sweep_2026-12-20_arabic_swarm', 'sweep_2026-12-02_boa', 'lit_2026-12-19_decourdemanche1899', 'sweep_2026-12-19_ahu_timor', 'sweep_2026-12-19_naples_arianna', 'sweep_2026-12-19_aut_manuscripta', 'sweep_2026-12-19_riksarkivet_skrivelser', 'sweep_2026-12-20_cehm_letterbooks', 'sweep_2026-12-20_vienna_paris_deep', 'sweep_2026-12-19_ginori_conti_paging', 'vetting_2026-12-19_wave4', 'vetting_2026-12-18_wave3', 'sweep_2026-12-18_decode_residue', 'sweep_2026-12-18_onb_arabic_papyri', 'sweep_2026-12-18_qalamos', 'sweep_2026-12-18_internetculturale', 'issue_leads_2026-12-17_diaz1886_altkeys', 'schmeh_ebl', 'sweep_2026-12-13_fort_sill', 'issue_leads_2026-12-10_madero1678', 'dudout_leads_2026-12-09_tamis', 'issue_leads_2026-12-08_kvant1377', 'dudout_tamis_2026-12-08_issue1519', 'sweep_2026-12-08_oenb_sru', 'dudout_leads_2026-12-05_issues1193_1215', 'sweep_2026-11_printed_editions_calendars', 'dudout_gotha_2026-12-04', 'dudout_naf1045_2026-12-04', 'dudout_leads_2026-12-04_charisius1659', 'dudout_existing_2026-12-04', 'dudout_leads_2026-11-25b', 'dudout_leads_2026-11-25', 'issue_leads_2026-12-03_lead2253_split', 'issue_leads_2026-12-03', 'sweep_2026-12-02_india2', 'sweep_2026-12-02_india', 'newberry_visit_2026-12-02', 'dudout_tkua_copenhagen_2026-12', 'dudout_tkua_haye_2026-12', 'issue_leads_2026-12-01', 'ljs51_pass', 'dudout_leads_2026-11-27_conde1651', 'sweep_2026-11-26_ktiv', 'sweep_2026-11-26_geniza_image_screen', 'sweep_2026-11-22_catalogue_review_pr910', 'sweep_2026-11-22_nara_t405', 'sweep_2026-11-22_qumran_passages', 'sweep_2026-11-22_mount_zion_cup', 'sweep_2026-11-22_qumran_249rz', 'sweep_2026-11-22_4q363', 'sweep_2026-11-22_ranked_qumran_passages', 'sweep_2026-11-26_geniza_followup', 'sweep_2026-11-24_arabic_treatises', 'sweep_2026-11-25_geniza_thorough', 'sweep_2026-11-22_ajbeling_mexico', 'laurens_bourdieu_1782', 'dudout_2026-11-19_benasque_d0042','sweep_2026-11-16_vat_lat_8214', 'sweep_2026-11-16_arabic_2', 'sweep_2026-11-15_wave18_printed2', 'sweep_2026-11-15_wave18_durham2', 'sweep_2026-11-15_wave16_printed', 'sweep_2026-11-15_wave17_chrome', 'sweep_2026-11-15_wave16_durham', 'sweep_2026-11-15_wave15_arabic2', 'sweep_2026-11-15_wave15_libraries', 'sweep_2026-11-15_arabic', 'sweep_2026-11-15_chrome_wave14', 'sweep_2026-11-15_chrome_wave13', 'sweep_2026-11-15_chrome_wave11', 'sweep_2026-11-15_chrome_wave10', 'sweep_2026-11-15_chrome_wave9', 'sweep_2026-11-15_chrome_wave8', 'sweep_2026-11-15_chrome_wave7', 'sweep_2026-11-15_gallica_omont_wave6', 'sweep_2026-11-15_oenb_deep', 'sweep_2026-11-15_uk_blocked_chrome', 'sweep_2026-11-15_continental_blocked_chrome', 'sweep_2026-11-15_tna_discovery', 'sweep_2026-11-15_swiss_french', 'sweep_2026-11-15_austria_swiss', 'sweep_2026-11-15_omont_naf', 'sweep_2026-11-14_africa_portugal', 'sweep_2026-11-14_africa_british_southafrica', 'sweep_2026-11-14_africa_north_east_literature', 'sweep_2026-11-14_africa_dutch_nordic', 'sweep_2026-11-14_omont_bnf', 'sweep_2026-11-14_dutch_own_sites', 'sweep_2026-11-14_dutch_oai', 'sweep_2026-11-14_pares_nobility_palermo', 'sweep_2026-11-14_hungaricana', 'sweep_2026-11-14_us_gaps', 'sweep_2026-11-14_german_state_dbs', 'sweep_2026-11-14_koc_ottoman_deep', 'sweep_2026-11-14_gsta_deep', 'sweep_2026-11-14_reachable_unlooked', 'sweep_2026-11-14_russia_ottoman_nordic', 'sweep_2026-11-14_rome_hab_africa', 'sweep_2026-11-13_nordic_paging', 'sweep_2026-11-13_jacar', 'sweep_2026-11-13_tkua_paging_5', 'sweep_2026-11-13_new_sources', 'sweep_2026-11-13_map_paging', 'sweep_2026-11-13_b174_backfill2', 'sweep_2026-11-13_b169_backfill', 'sweep_2026-11-11_tkua_paging_4', 'sweep_2026-11-11_dutch_2', 'sweep_2026-11-11_tkua_paging_3', 'sweep_2026-11-11_dutch_oai', 'sweep_2026-11-11_tkua_paging_2', 'sweep_2026-11-11_riksarkivet_paging', 'sweep_2026-11-11_tkua_paging', 'sweep_2026-11-11_nordic', 'sweep_2026-11-11_us_uk_leftovers', 'sweep_2026-11-11_printed_series', 'sweep_2026-11-11_german', 'sweep_2026-11-11_southeast', 'sweep_2026-11-11_asia', 'sweep_2026-11_undeciphered_phrases', 'sweep_2026-11_baltic_hungary_chrome', 'sweep_2026-11_baltic_archives', 'sweep_2026-11_swiss_cantonal', 'sweep_2026-11_canada_chrome', 'sweep_2026-11_siblings_nov9', 'sweep_2026-11_oceania_chrome', 'sweep_2026-11_canada_provincial', 'sweep_2026-11_oceania_libraries', 'sweep_2026-11_digital_ms_libraries', 'sweep_2026-11_chrome_leftovers', 'sweep_2026-11_pares_fulltext_centuries', 'sweep_2026-11_pares_diversos_19c', 'sweep_2026-11_slovak_croatia_findingaids', 'sweep_2026-11_austria_german_states', 'sweep_2026-11_netherlands_regional', 'sweep_2026-11_mirka_cryptoworld', 'sweep_2026-11_literature_lists', 'sweep_2026-11_manus_italian_libs', 'sweep_2026-11_spain_nobility_aca', 'sweep_2026-11_ireland_uk_univ', 'sweep_2026-11_france_departmental', 'sweep_2026-11_belgium_kbr_arch', 'sweep_2026-11_denmark_sweden_more', 'sweep_2026-11_bellievre_gallica', 'sweep_2026-11_naples_palermo', 'sweep_2026-11_an_digitised', 'sweep_2026-11_vatlib_letters', 'sweep_2026-11_asf_map_paging_2', 'sweep_2026-11_asf_map_paging', 'sweep_2026-11_digivatlib', 'sweep_2026-11_riksarkivet_consuls', 'sweep_2026-11_turin_chrome', 'sweep_2026-11_czech_chrome', 'sweep_2026-11_asf_florence_2', 'sweep_2026-11_asf_florence', 'sweep_2026-11_riksarkivet_west', 'sweep_2026-11_italian_state_retry', 'sweep_2026-11_czech_slovak', 'sweep_2026-11_bnp_portugal', 'sweep_2026-11_kb_netherlands', 'sweep_2026-11_riksarkivet_turcica', 'gallica_sweep', 'vetting_2026-11', 'dudout_leads_2026-11-04', 'nyc_sweep', 'sweep_2026-11_A_halfdone', 'sweep_2026-11_B_unswept_south', 'sweep_2026-11_D_east_north', 'wainut_leads_2026-11-03', 'sweep_2026-11_us_blocked', 'sweep_2026-11_uk_retest', 'sweep_2026-11_german_portals_2', 'sweep_2026-11_es_hispana', 'sweep_2026-11_es_bvpb', 'sweep_2026-11_es_bdcyl', 'sweep_2026-11_german_portals', 'chrome_pass_2026-11', 'sweep_2026-11_ape', 'sweep_2026-11_hungary_czech', 'sweep_2026-11_vatican_rome', 'sweep_2026-11_uk_ireland', 'sweep_2026-11_archivportal_more', 'sweep_2026-11_hhsta_ais', 'sweep_2026-11_riksarkivet_volumes', 'sweep_2026-11_tna_state_papers', 'sweep_2026-11_calames_rest', 'sweep_2026-11_russia', 'sweep_2026-11_ottoman_turkish', 'sweep_2026-11_polish_harvest', 'nationaal_archief','torre_do_tombo', 'pares_ags', 'polish_archives', 'scandinavia', 'medici_bia',
          'founders_emlo', 'central_archives', 'archivportal_d', 'nara_catalog', 'nara_state', 'nara_military',
          'nara_triage_a', 'nara_triage_b', 'nara_triage_c', 'nara_triage_d', 'nara_triage_e',
          'nara_triage_f', 'nara_triage_g', 'nara_triage_h', 'nara_triage_i', 'nara_triage_j', 'nara_triage_k', 'nara_triage_l', 'us_loc', 'us_clements', 'us_friedman', 'us_beinecke_folger', 'us_huntington', 'chi_newberry', 'chi_nara', 'chi_polish', 'chi_riverbank', 'chi_uchicago', 'chi_consortium', 'chi_carli_uic', 'chi_pritzker_chm_cpl', 'chi_northwestern', 'chi_chrome_pass', 'vat_vatican', 'aut_hhsta', 'uk_tna', 'jacar', 'ia_meta', 'ia_fulltext', 'hathitrust', 'europeana', 'ia_pass2_a', 'ia_pass2_b', 'ia_pass2_c', 'venice_milan_decode', 'venice_milan_print', 'milan_archives', 'venice_archives', 'asia_india', 'asia_sinica', 'asia_anri', 'canada_lac', 'oceania_naa', 'latam_mexico', 'latam_brazil', 'latam_southcone', 'latam_north', 'qdl', 'dudout_leads_2026-10-29', 'archiveshub']
REQUIRED = ['year', 'date', 'title', 'correspondents', 'place', 'language', 'region', 'period', 'shelfmark',
            'folio_note', 'cls', 'status', 'why', 'importance', 'solvability', 'difficulty', 'score_note', 'verify',
            'links', 'seen', 'source']
REGIONS = {'England', 'France', 'Italy', 'Spain', 'Portugal', 'Low Countries', 'Central Europe', 'Germany',
           'Scandinavia', 'Poland-Lithuania', 'Papacy', 'Americas', 'Other'}
PERIODS = {'15th century', '1497-1559', '1560-1589', '1589-1598', '1598-1610', '1611-1650', '1651-1700',
           '1701-1800', '1801-1900', '1901-1950', '1951-2000', 'unknown'}


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


RESERVE_DAYS, RESERVE_MAX = 30, 10


def live_reservations(entries, today):
    """{holder, lower case: count} of finders' reservations whose "until" has not passed (claims are counted apart)."""
    n = {}
    for e in entries:
        r = e.get('reserved')
        if isinstance(r, dict) and r.get('by') and r.get('kind') != 'claim' and str(r.get('until', '')) >= today.isoformat():
            n[r['by'].strip().lower()] = n.get(r['by'].strip().lower(), 0) + 1
    return n


def reserve(row, held, today):
    """The stamped "reserved" block for a sweep row, or (None, why) when it is malformed or past the cap."""
    r = row.get('reserved')
    if not isinstance(r, dict) or not isinstance(r.get('by'), str) or not r['by'].strip():
        return None, 'reserved must be {"by": "<name or handle>"}: merged unreserved'
    who = r['by'].strip()
    if held.get(who.lower(), 0) >= RESERVE_MAX:
        return None, f'{who} already holds {RESERVE_MAX} reservations: merged unreserved'
    held[who.lower()] = held.get(who.lower(), 0) + 1
    out = {'by': who, 'since': today.isoformat(), 'until': (today + datetime.timedelta(days=RESERVE_DAYS)).isoformat()}
    if r.get('note'): out['note'] = str(r['note'])
    return out, ''


def main(write):
    cat = json.load(open(os.path.join(ROOT, 'catalogue.json'), encoding='utf-8'))
    leads_path = os.path.join(ROOT, 'research', 'leads.json')
    ld = json.load(open(leads_path, encoding='utf-8'))
    leads = ld['leads']
    entries = cat['entries'] + leads              # dedup and id allocation see both; only leads are written
    mp = os.path.join(HERE, 'merged.json')
    prev = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else []
    done = {(m['sweep'], m['row']) for m in prev}  # merged once; if since closed and removed, not re-added
    next_id = max([e['id'] for e in entries] + [m['id'] for m in prev]) + 1  # ids are not reused
    have_shelf = {norm(e.get('shelfmark')) for e in entries}
    have_decode = {d for e in entries for d in e.get('decode_ids') or []}
    exclude = json.load(open(os.path.join(HERE, 'exclude.json'), encoding='utf-8'))
    notes = json.load(open(os.path.join(HERE, 'notes.json'), encoding='utf-8'))
    added, problems, log = [], [], []
    today = datetime.date.today()
    held = live_reservations(entries, today)
    for sweep in SWEEPS:
        path = os.path.join(ROOT, 'research', sweep, 'candidates.json')
        if not os.path.exists(path):
            print(f'{sweep}: no candidates.json')
            continue
        rows = json.load(open(path, encoding='utf-8'))
        kept = 0
        for i, r in enumerate(rows):
            if (sweep, i) in done:
                continue
            if str(i) in exclude.get(sweep, {}):
                log.append(f'{sweep}[{i}] excluded: {exclude[sweep][str(i)]}')
                continue
            if str(i) in notes.get(sweep, {}):
                r = dict(r, status=r['status'].rstrip() + ' ' + notes[sweep][str(i)])
            miss = [k for k in REQUIRED if k not in r]
            bad = []
            if r.get('region') not in REGIONS: bad.append(f"region {r.get('region')!r}")
            if r.get('period') not in PERIODS: bad.append(f"period {r.get('period')!r}")
            if r.get('cls') not in ('A', 'B', 'C'): bad.append(f"cls {r.get('cls')!r}")
            for k in ('importance', 'solvability', 'difficulty'):
                if not isinstance(r.get(k), int) or not 1 <= r[k] <= 5: bad.append(f'{k} {r.get(k)!r}')
            if not isinstance(r.get('year'), int): bad.append(f"year {r.get('year')!r}")
            if miss or bad:
                problems.append(f'{sweep}[{i}] {r.get("title", "")[:60]}: missing {miss} bad {bad}')
                continue
            if norm(r['shelfmark']) in have_shelf or have_decode & set(r.get('decode_ids') or []):
                log.append(f'{sweep}[{i}] duplicate of an existing entry: {r["shelfmark"]}')
                continue
            e = {'id': next_id, 'counted': True}
            e.update({k: r[k] for k in r if k not in ('id', 'counted')})
            e.setdefault('ark', '')
            if 'reserved' in r:
                block, why = reserve(r, held, today)
                if block: e['reserved'] = block
                else:
                    del e['reserved']
                    log.append(f'{sweep}[{i}] {why}')
            # needs_archive_scan "yes" = nothing to work from online: the site shows the "needs archive scans" pill
            if r.get('needs_archive_scan') == 'yes':
                e.setdefault('access', 'archive')
            elif 'needs_archive_scan' not in r:
                log.append(f'{sweep}[{i}] has no needs_archive_scan: archive access not recorded')
            e['scored'] = 'sweep'
            leads.append(e)
            have_shelf.add(norm(r['shelfmark']))
            have_decode |= set(r.get('decode_ids') or [])
            added.append({'id': next_id, 'sweep': sweep, 'row': i, 'title': r['title']})
            next_id += 1
            kept += 1
        print(f'{sweep}: {len(rows)} rows, {kept} new')
    for p in problems: print('PROBLEM', p)
    for l in log: print(l)
    print(f'total new: {len(added)}' + ('' if write else ' (dry run)'))
    if write and added:
        with open(leads_path, 'w', encoding='utf-8') as fh:
            json.dump(ld, fh, ensure_ascii=False, indent=1)
            fh.write('\n')
        json.dump(prev + added, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main('--write' in sys.argv)
