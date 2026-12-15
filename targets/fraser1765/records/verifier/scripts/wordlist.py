"""Fixed word list for the Fraser 1765 verification (frozen in PLAN.md before any decoding)."""
import os
ONE = {"a", "i", "o"}
TWO = set("""am an as at be by do go he if in is it me my no of oh on or so to up us we ye ah ho lo""".split())
# Eighteenth-century spellings and common period forms (fixed in advance)
PERIOD = set("""shew shewn shewed shewing compleat publick musquet musquets chuse untill till sett waggon waggons
connexion antient antients onely allso allready alledge alledged staid oweing gaol tho thro altho
recd recieved recieve recieving freind freinds beleive beleived cloathing cloaths hither thither whither
whilst amongst ye yt wch ould expence expences encrease encreased encamp encamped
indians savages savage traders trader peltry peltries pirogue pirogues batteau batteaux bateau bateaux
canoe canoes convoy detachment excellency hon honble humble obedient servt servant""".split())
# Proper names fixed in advance (Indian nations and Illinois-country places of 1765), several spellings each
NAMES = set("""illinois illinoise illinoes ilinois ouabache wabache wabash ouabash croghan pontiac pondiac ponteack pontiack
joseph st sauteurs sauteur saulteurs chippawas chippawa chippewas chippewa chipeways ottawas ottawa outawas outaouas
ottawais potawatamies pottawatamies potawatomi poutouatamis pouteatamies pottawatimies puans
miamis miami twightwees twightwee kickapous kickapoos kickapoo mascoutens mascoutins piankashaws piankeshaws
weas ouiatanon ouiatanons ouiatenon kaskaskias kaskaskia kaskaskies cahokias cahokia cahokies peorias peoria
osages osage missouri missouris shawnees shawanese delawares delaware senecas mingoes wyandots hurons
detroit miamis vincennes vincent chartres fort pitt pittsburgh orleans new louisiana mississippi ohio
illinois natchez arkansas quebec canada montreal gage fraser frazer sinnott ross stirling mackintosh bradstreet
farmar loftus kerlerec aubry dabbadie st ange saint louis paincourt genevieve laclede pierre
english french spanish britain british king""".split())
_base = None
def _load():
    global _base
    if _base is None:
        with open('/usr/share/dict/words') as f:
            _base = {w.strip().lower() for w in f if len(w.strip()) >= 3}
    return _base
SUFFIXES = ["s", "es", "ed", "d", "ing", "er", "ers", "ly", "n", "en", "ies", "ied"]
def is_word(w):
    w = w.lower()
    if not w or '?' in w:
        return False
    if len(w) == 1:
        return w in ONE
    if w in TWO or w in PERIOD or w in NAMES:
        return True
    if len(w) == 2:
        return False
    b = _load()
    if w in b:
        return True
    for s in SUFFIXES:
        if w.endswith(s) and len(w) - len(s) >= 3:
            stem = w[:-len(s)]
            if stem in b or stem in PERIOD or stem in NAMES:
                return True
            if s in ("ies", "ied") and stem + "y" in b:
                return True
            if s in ("ed", "ing", "er", "ers") and stem + "e" in b:
                return True
            if s in ("ed", "ing") and len(stem) >= 4 and stem[-1] == stem[-2] and stem[:-1] in b:
                return True
    return False
