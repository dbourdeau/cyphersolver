"""Write candidates.json for the 18 Dec 2026 Internet Culturale / Manus sweep. Rows are leads, not catalogue entries.

    python -I -X utf8 make_candidates.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MANUS = "https://manus.iccu.sbn.it/o/manus-api/title?id="
TECA = "https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr="
SRC = "Manus Online API (ICCU; Internet Culturale's manuscript records), sweep_2026-12-18_internetculturale"


def row(**k):
    base = {"place": "unknown", "language": "Italian", "region": "Italy", "seen": "description",
            "source": SRC, "needs_archive_scan": "no",
            "access_note": "BNCF Teca viewer, public, no login; images fetched by plain HTTP (teca_get.py)",
            "prior_art": "open as far as checked (18 Dec 2026: known.py on the shelfmark and Ginori Conti numbers, no hit; "
                         "Lorenzo de' Medici, Lettere, Tomokiyo, Lasry and DECODE not searched for this letter)"}
    base.update(k)
    return base


ROWS = [
    row(year=1508, date="20 Jan 1508 (XX Ian. MDVII, Florentine style), copy dated 17 Jan 1507 on c. 4r",
        title="Giovanni Ridolfi, Florentine orator at the French court, to Piero Soderini: letter wholly in cipher, no decipherment",
        correspondents="Giovanni Ridolfi -> Piero Soderini, gonfaloniere", place="Blois", period="1497-1559",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.111, cc. 3r-4v (Manus record 610820; BNCF inv. 3422805)",
        folio_note="c. 3r viewed: a clear heading line, then about 28 lines of letter cipher (symbols, letters, digits), no interlinear gloss",
        cls="C", status="Manus: 'In scrittura cifrata' for cc. 3-4; the sibling letter cc. 1r-2v (Blois, 25 Nov 1507) is 'per la maggior parte in "
        "scrittura cifrata (decrittata in interlinea da una mano diversa)'. Scan c. 3r viewed 18 Dec 2026.",
        why="A long 1508 Florentine diplomatic cipher from Louis XII's court; the sibling cc. 1-2 carries an interlinear decipherment in the same "
            "system, so the key can be rebuilt from it.",
        importance=4, solvability=5, difficulty=2,
        score_note="Scored from the image (c. 3r) and the Manus description",
        verify="Transcribe cc. 1r-2r with the interlinear decipherment, build the key, apply to cc. 3r-4r. Check the Ridolfi legation edition first.",
        links=[{"label": "BNCF Teca images", "href": TECA + "BNCF0003826827"}, {"label": "Manus record", "href": MANUS + "610820"}],
        seen="image"),
    row(year=1486, date="24 April, year not given (Lorenzo's lifetime; Rucellai at Naples, probably 1486-87)",
        title="Bernardo Rucellai to Lorenzo de' Medici from Naples: letter in part cipher, no decipherment",
        correspondents="Bernardo Rucellai -> Lorenzo de' Medici", place="Naples", period="15th century",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.140, c. 5r-v (Manus record 611159; BNCF inv. 3423266)",
        folio_note="c. 5r viewed: about 25 lines of clear text with about 12 cipher runs (one to two lines each) of symbols and letters, no gloss",
        cls="C", status="Manus: 'Lettera in parte cifrata'; summary of the clear content (talks with the Duke of Calabria and King Ferrante, "
        "the pope and Girolamo Riario). Scan c. 5r viewed 18 Dec 2026.",
        why="Medici diplomacy at Naples in the 1480s; cipher runs set in clear context make cribs easy (papa, re, duca).",
        importance=4, solvability=4, difficulty=2,
        score_note="Scored from the image (c. 5r)",
        verify="Transcribe the runs; try the Ginori Conti 29.114.a Florentine key sheets and a homophonic solve with the clear context; check "
               "Lorenzo de' Medici, Lettere (1486-87 volumes) for a printed text.",
        links=[{"label": "BNCF Teca images", "href": TECA + "BNCF0003828101"}, {"label": "Manus record", "href": MANUS + "611159"}],
        seen="image"),
    row(year=1514, date="14 Oct 1514 (received 4 Nov 1514)",
        title="Ser Agostino, chancellor with ambassador Giovanni Corsi in Spain, to Niccolo Michelozzi: one short run of figures",
        correspondents="Ser Agostino -> Niccolo Michelozzi", place="Valladolid", period="1497-1559",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.107, c. 10r-v (Manus record 610419; BNCF inv. 3422635)",
        folio_note="c. 10r viewed: one line of figures near the foot (about 15 groups) with some digits written above; otherwise clear",
        cls="A", status="Manus: 'Alcune righe cifrate'. Scan viewed: a single short figure run, partly glossed with numbers above.",
        why="Too short to matter alone; a crib for the Corsi embassy cipher if other pieces turn up.",
        importance=1, solvability=2, difficulty=3, score_note="Scored from the image (c. 10r)",
        verify="Only with a Corsi embassy key.",
        links=[{"label": "BNCF Teca images", "href": TECA + "BNCF0003826480"}, {"label": "Manus record", "href": MANUS + "610419"}],
        seen="image"),
    row(year=1488, date="undated (Lorenzo de' Medici's time: Virginio Orsini, ser Santi da Terni and the Baglioni question place it about 1488-89)",
        title="Medici-circle letter on the Baglioni of Perugia, with two lines of cipher, no decipherment",
        correspondents="unknown (Medici chancery circle; Manus names Pier Filippo Pandolfini and Ludovico [Sforza] as cited)", period="15th century",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.137 (cc. 1-39), c. 16r-v (Manus record 611145; BNCF inv. 3423213)",
        folio_note="c. 16r viewed: 17 clear lines; lines 9-10 hold a cipher run of about 50 signs (letters, digits, symbols), no gloss",
        cls="B", status="Manus: 'Lettera in parte cifrata'. Lead 2217 is c. 13r of the same folder (a separate biglietto); c. 16r is a different piece.",
        why="A short run in a clear Medici letter; same fund and decade as the 29.114.a key sheets, so a key test is cheap.",
        importance=2, solvability=3, difficulty=3, score_note="Scored from the image (c. 16r)",
        verify="Transcribe the run and test the Ginori Conti 29.114.a keys and the 29.140 Rucellai system.",
        links=[{"label": "BNCF Teca images (seq. 31)", "href": TECA + "BNCF0003827870"}, {"label": "Manus record", "href": MANUS + "611145"}],
        seen="image"),
    row(year=1515, date="undated (the folder cc. 72-101 holds pieces of 1515)",
        title="Unsigned Medici-circle letter (minute) 'in parte cifrata': heavily abbreviated, cipher content uncertain",
        correspondents="unknown", period="1497-1559",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.137 (cc. 72-101), c. 96r (Manus record 611180; BNCF inv. 3423209)",
        folio_note="c. 96r viewed: a clear, much-abbreviated minute; only a few sign groups look like code (e.g. 'ooo', numerals); no long cipher run seen",
        cls="A", status="Manus: 'Lettera in parte cifrata'. The scan shows at most a handful of code groups or names.",
        why="Probably name codes only; kept so the Manus claim is recorded as checked.",
        importance=1, solvability=1, difficulty=3, score_note="Scored from the image (c. 96r)",
        verify="Read at full size before spending time on it.",
        links=[{"label": "BNCF Teca images (seq. 191)", "href": TECA + "BNCF0003827870"}, {"label": "Manus record", "href": MANUS + "611180"}],
        seen="image"),
    # --- from the whole-fund Ginori Conti screen (521 Manus records) ---
    row(year=1513, date="10 Sept 1513",
        title="Roberto Acciaiuoli, Florentine orator in France, to Niccolo Capponi: letter with about 24 lines of cipher, no decipherment",
        correspondents="Roberto Acciaiuoli -> Niccolo Capponi", place="Amiens", period="1497-1559",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.79, cc. 1r-2v (Manus record 612681; BNCF inv. 3421656)",
        folio_note="c. 1r clear; c. 1v viewed: 4 clear lines, about 14 cipher lines, 2 clear, about 8 more cipher lines (last ones faded); "
                   "letters and symbols with superscript digits 2-4 over many signs (homophone or nulls marks); no gloss. c. 2r not viewed",
        cls="C", status="Manus: 'Carteggio, 1r-2v (CIFRATA)'. Scans c. 1r and 1v viewed 18 Dec 2026.",
        why="Same orator, place and season as the ASF Mediceo glossed pair (Acciaiuoli, Amiens, 23 Oct 1513, 'Copia di lettera ... in clear'; "
            "sweep_2026-11_asf_florence_2 items 190/191), so the key can very likely be rebuilt from that pair and applied here.",
        importance=4, solvability=5, difficulty=2, score_note="Scored from the image (c. 1v)",
        verify="Rebuild the Acciaiuoli 1513 key from the ASF 190/191 pair, then transcribe c. 1v-2r here; check Acciaiuoli's printed "
               "legation letters (Desjardins, Négociations II) first.",
        links=[{"label": "BNCF Teca images", "href": TECA + "BNCF0003831109"}, {"label": "Manus record", "href": MANUS + "612681"}],
        seen="image"),
    row(year=1496, date="15 Oct 1496 ('xv octobris 1496'; received the same month)",
        title="'Amicus noster' (Carlo Martelli, Rome) to Domenico Bonsi: letter almost wholly in letter cipher, no decipherment",
        correspondents="Carlo Martelli (signs 'Amicus noster') -> Domenico Bonsi", place="Rome", period="15th century",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64), c. 62r-v (Manus record 612825; BNCF inv. 3422158)",
        folio_note="c. 62r viewed: about 22 lines, roughly four-fifths cipher in a single alphabet of letter-like signs, with clear words between "
                   "('alla supp(lica)', 'al piombo', 'ordinario'); dated and signed in clear; no gloss",
        cls="C", status="Manus: 'LETTERA CIFRATA'. Martelli's clear letters to Bonsi of 11 Sept, 13 Oct and 22 Oct 1496 sit beside it (cc. 60-63).",
        why="A long, apparently simple substitution in a dated Roman letter of the Alexander VI years, with clear context words and clear sibling "
            "letters from the same writer: a straight ciphertext-only target.",
        importance=3, solvability=5, difficulty=1, score_note="Scored from the image (c. 62r)",
        verify="Transcribe c. 62r-v; frequency analysis in Italian; use the clear siblings cc. 60-63 for names (Bonsi's supplica, the piombo).",
        links=[{"label": "BNCF Teca images (seq. 123)", "href": TECA + "BNCF0003832102"}, {"label": "Manus record", "href": MANUS + "612825"}],
        seen="image"),
    row(year=1491, date="27 Jan 1491 (received 29 Jan, answered 30 Jan)",
        title="Ser Antonio da Colle to Niccolo Michelozzi: clear letter with about ten cipher runs, no decipherment",
        correspondents="Antonio da Colle -> Niccolo Michelozzi", place="Florence ('nel bancho')", period="15th century",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.d (cc. 27-46), c. 40r-v (Manus record 612819; BNCF inv. 3422135)",
        folio_note="c. 40r viewed: about 32 lines of clear text with about ten short runs (3-20 signs) of letters, digits and symbols; no gloss",
        cls="B", status="Manus: 'Carteggio, 40r-v [cifrata]'; the summary says the writer avoids naming people (Todi, Perugia). Scan viewed.",
        why="Short runs in clear context (Todi, the castellan, Perugia); a likely member of the Medici-chancery family with the 1480s-90s Ginori "
            "Conti letters, so a shared key would read several pieces at once.",
        importance=2, solvability=3, difficulty=3, score_note="Scored from the image (c. 40r)",
        verify="Transcribe the runs and test against the 29.114.a keys and the 29.140 / 29.137 systems.",
        links=[{"label": "BNCF Teca images (seq. 79)", "href": TECA + "BNCF0003832102"}, {"label": "Manus record", "href": MANUS + "612819"}],
        seen="image"),
    row(year=1513, date="23 May 1513",
        title="Piero Dovizi da Bibbiena to Niccolo Michelozzi from Venice: one line in cipher and a run of figures on the address leaf",
        correspondents="Piero Dovizi da Bibbiena -> Niccolo Michelozzi", place="Venice", period="1497-1559",
        shelfmark="Florence, Biblioteca nazionale centrale, Ginori Conti 29.105.b, c. 27r-v (Manus record 610416; BNCF inv. 3422621)",
        folio_note="not viewed; Manus: 'Aggiunge una riga in linguaggio cifrato' and 'A c. 27v ... alcuni numeri, forse un messaggio cifrato'",
        cls="A", status="Description only.",
        why="Short, but the ASF Mediceo sweep holds Bibbiena's Venice 1512 letters with sign runs (sweep_2026-11_asf_florence_2 item 189 and the "
            "key strip 189 bis), so it can join that family.",
        importance=1, solvability=2, difficulty=3, score_note="Scored from the Manus description",
        verify="View c. 27r-v (BNCF0003826394) and compare with ASF MdP 189 / 189 bis.",
        links=[{"label": "BNCF Teca images", "href": TECA + "BNCF0003826394"}, {"label": "Manus record", "href": MANUS + "610416"}]),
]


def main():
    p = os.path.join(HERE, "candidates.json")
    json.dump(ROWS, open(p, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print(len(ROWS), "rows ->", p)


if __name__ == "__main__":
    main()
