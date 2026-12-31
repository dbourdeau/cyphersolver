"""Writes ready.json (one record). Offline."""
import json
u="https://www.arquivo.museu.presidencia.pt/viewer?id=132177&recordType=Description"
r=dict(title="Civil governor of Horta to the Minister of the Interior, telegram of 5 August 1911 on the American school ship Ithaca, with a coded ending",year=1911,date="5 August 1911 (received 6 August)",
correspondents="Civil governor of Horta, Azores → António José de Almeida, Minister of the Interior",place="Horta, Azores",language="Portuguese with numeric code groups",region="Portugal",period="1901-1950",
shelfmark="Museu da Presidência da República, PT/MPR/AAJA/CX257/0039",
folio_note="Record 132177, two images: sheet 1 is image 2, sheet 2 is image 1. The heading says three sheets; the third, with the end of the coded text, is not in the record.",
cls="B",importance=2,solvability=3,difficulty=3,
status="The coded ending has no reading written on it. The first two thirds of the telegram are in clear.",
why="The harbour health officer at Horta refused free pratique to the American school ship Ithaca, the commander protested, and the governor asked Lisbon to decide. What he adds about the officer's conduct he put in code.",
score_note="15 different code groups on the sheet, mixed with clear words; a third sheet is missing.",
verify="Look for the third sheet, and for more glossed telegrams of August 1911 to widen the key.",
source="Museu da Presidência da República, Lisbon, Arquivo António José de Almeida, PT/MPR/AAJA/CX257/0039",
links=[dict(label="Scan, record 132177",href=u),dict(label="Museum archive record",href="https://www.arquivo.museu.presidencia.pt/details?id=132177")],
access="image",seen="image",needs_archive_scan="no",scored="vetted",counted=True,
vetting=dict(date="2026-12-24",by="Claude Opus 5.6 swarm, lane mpr2",verdict="open",
seen=dict(kind="scan",where=u,extent="both images viewed",cipher="\"97829 53014 32114 procedeu 44111 69824 s com 61415 impondo\" ... \"34623 38431 18048 vindo 08631 permittindo 11723 87030? 06223 96227 s destinados 48734 fazendo\""),
prior_art=dict(decode="Not checked again on 24 Dec; the lane of 22 Dec found no Portuguese government record of 1911-1917 in the local DECODE dump.",tomokiyo="Not checked for this telegram; the lane of 22 Dec found no page on these Portuguese codes.",lasry="Not checked for this telegram.",edition="Not checked beyond the web search below.",literature="One web search on the Ithaca at Horta in August 1911 found nothing on the incident or the telegram."),
key_check="Interior Ministry code of August-September 1911, of which glossed telegrams from the frontier give 152 values (hunt_2026-12-22/mpr/keys.json). They read 3 of the 15 groups, and all three fit: 97829 devo, 69824 dia (followed by a plural s), 11723 des- (after \"permittindo\", so probably desembarque). The other twelve are not in the key. The groups are not in the June 1911 telegrams of entry 11999.",
duplicates="known.py for AAJA/CX257/0039: no hits. All records of box CX257 on the list of 22 Dec were opened by the two lanes; no copy in clear and no third sheet met.",
searches=[dict(query="known.py \"AAJA/CX257/0039\" \"Horta\" \"1911\"",result="No record with this shelfmark."),dict(query="Script, 24 Dec 2026: the code groups against the json files of the hunts of 21 and 22 Dec",result="None in another Portuguese Interior telegram; five recur by chance in unrelated lists."),dict(query="Web, 24 Dec 2026: Horta August 1911 American school ship \"Ithaca\" quarantine guarda-mor civil governor Faial telegram code Ministério do Interior cifra 1911",result="Nothing on the ship at Horta or on the code.")]),
hunt_lane="mpr2",repository="mpr")
open('ready.json','w',encoding='utf8',newline='\n').write(json.dumps([r],ensure_ascii=False,indent=1)+'\n')
