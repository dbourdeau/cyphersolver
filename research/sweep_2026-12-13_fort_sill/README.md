# NARA Fort Sill sweep (2026-12-13)

minimumnz with OpenAI Codex GPT-6, following up [issue 2022](https://github.com/dbourdeau/cyphersolver/issues/2022).
One **unvetted** lead. The project assigns an ID at merge. Until then
`vet.py --check` cannot take this row because it requires an existing lead ID.

## What survives online

I read the whole [Office of the Chief of Staff cross-reference card](https://catalog.archives.gov/medialz/dc-metro/rg-165/2824985_M1194/M1194-249/M1194-249-0353.jpg)
at its native 1416 × 2312 pixels, [M1194 roll 249](https://catalog.archives.gov/id/118519481),
frame 0353 only. The heading names Major Harry L. Watson at Fort Sill,
Oklahoma. The 27 October 1934 entry, 4131-831, describes “Two Spanish
codes re some treasure”. Its final place name wraps at the clipped right
edge, approximately *Cam[?] / p Witchta*, followed by the Navajo Mountains.
The [Army’s post history](https://history.army.mil/portals/143/Images/Publications/catalog/23-4.pdf#page=404)
identifies Camp Wichita as Fort Sill’s former name. That makes it a useful
search variant. The reading of the clipped line and the location remain uncertain.

The 30 October G-2 reply marked -1 reports that the examiner could not
recognize code groups. It refers to a message in the singular. The two
reported codes might belong to one document. The card contains no groups,
key or plaintext of its own. The dates, place and correspondent in the
candidate describe the submission. No evidence here dates the purported
codes or verifies a cache of treasure.

## Reproduce the index search

I reused the public RG 165 catalogue shards downloaded for the James search.
The [bucket listing](https://nara-national-archives-catalog.s3.amazonaws.com/?list-type=2&prefix=descriptions/record-groups/rg_165/)
and public frame required no login. For the Watson hit alone use shard
191 (SHA-256 `7d6e20e249cce17c3eb4ceb517fd36656d936a0ab89cf37364362168317be5df`).
The full sample used shards 1 through 400, about 1.7 GB. NARA may repack them.

~~~sh
d=$(mktemp -d)
base=https://nara-national-archives-catalog.s3.amazonaws.com/descriptions/record-groups/rg_165
for n in $(seq 1 400); do
    curl -fsSL "$base/rg_165-$n.jsonl" -o "$d/$n.jsonl" || exit 1
done
python index_cards.py "$d"
~~~

Across 1,114,329 objects with nonempty extracted text, counting once per
object per regex, these are the counts for the six queries in the script.

| Query | Hits | Result |
| --- | ---: | --- |
| file | 1 | 4131-831 with OCR substitutions allowed |
| officer | 1 | Watson, Harry L. |
| mountains | 1 | Navajo Mount- |
| treasure | 1 | 4131 followed within 150 characters by treasure |
| camp | 3 | Includes the OCR split *Can p Witchta*. Both others concern Wichita Falls, Texas |
| phrase | 5 | Spanish code or codes |

Only Watson matched all six. The other phrase hits concerned a separate
1918 report (M1194-204-1208), correspondence to Victoria Angeles in 1918
(M1194-008-0460), and legal codes (M1024-099-0144 and M1024-094-0878).
These were excluded on the extracted text. The survey cannot exclude
cross-references missed by OCR or documents without indexed text.

## Checks before registration

- **Duplicates.** Ran archive_sweep_2026-10/known.py in a sparse checkout
  on 4131-831, Watson, Harry L. Watson, Fort Sill and Camp Witchta.
  No hits. Also searched the Git tree including the full research folder,
  target notes and ledgers for the file, name and frame. Catalogue 682
  (4131-829, Cavenaugh) and 686 (4131-788, James) are separate files.
- **DECODE.** The project’s decode_search.py gave zero pages for 4131-831,
  Fort Sill and Watson. RG 165 gave two pages, with unrelated record numbers
  ending in 165 in the first five rows. The local RDF snapshot also lacked
  Watson and 4131-831. These keyword checks are weak negative evidence.
- **Tomokiyo.** The repository's unsolved.htm lacked Watson, Fort Sill and
  4131-831. Web search for `site:cryptiana.web.fc2.com Watson treasure 1934 Fort Sill`
  returned no results.
- **Lasry.** The [key list](https://cryptiana.web.fc2.com/code/GL.htm)
  lacked Watson, Fort Sill and 4131-831. The query `George Lasry "Fort Sill"
  Spanish treasure HistoCrypt Cryptologia` surfaced unrelated literature.
- **Edition.** Searched `"4131-831" "Watson" National archives edition calendar index MID 1934`.
  No edition identified. The index itself records the negative reply.
- **Literature.** Searches for `"4131-831" treasure decipher military intelligence`,
  `"Harry L. Watson" "Fort Sill" treasure cipher 1934` and
  `"Camp Wichita" "Navajo" treasure Spanish codes Oklahoma` found no matching reading.
- **Key and access.** No associated key identified or tested. The public
  source stops at the index. Check NARA College Park, RG 165 entry 65,
  4131-831 and the -1 reply for enclosures, return instructions and later
  annotations. The original must be inspected before deciding whether
  this is a cipher. No archive order has been placed.
