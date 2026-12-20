# DECODE new records sweep, 19 Dec 2026

- Re-dumped the public list (api/list/Records, 21 pages): 10,106 records, identical to list.json (0 new ids; max id 10198).
- Probed api/view/Records/<id> from 10199 to 10258 (60 consecutive "No records found"); spot checks 10500 and 11000 also empty. Control id 10198 returned normally.
- No new records, so no ciphertexts to vet. Nothing written to candidates.json (empty list).
