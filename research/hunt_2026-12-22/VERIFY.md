# Second reader: checking staged records against their scans

You did not write these records. Assume nothing in them is right. For **every** record in `<lane>/ready.json` (not a sample):

1. Open the scan pages it cites yourself, at a size at which the digits read clearly (about 1,400 px high or more; crop if needed).
   Local PDFs: `C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/wbh2/`. Otherwise use the record's link, one request every 3 s.
2. Check against the page: that the page is the one cited; sender, receiver and direction; date; number; group form and count; every group quoted.
3. Look between and under the lines, in the margins and on the two pages before and after, for pencilled readings, translations or clear copies,
   faint ones included. A record that says "no reading" where there is one is the worst error.
4. Compare the opening groups with the catalogue and the other lanes (`wbh_d/lookup.py`, `wbh_c/build_index.py`) for a repeat.
5. Check that every statement in `status`, `why`, `verify`, `vetting` and `key_check` is supported. Delete or correct what is not. Where a claimed
   search left no trace in the lane's README, notes or scripts, write "not checked".

Write `<lane>/verified.json`: a list of {n, title, verdict: "ok" | "corrected" | "reject", changes, evidence}. Apply corrections directly to
`ready.json`; move rejects to `held.json` with the reason. A sheet with a full reading is a reject; one with a partial gloss stays only if most of
the message is unread, and the record must say so. Run `check.py <lane>` at the end. Do not add new records, use git or edit files outside the lane.
Final reply under 150 words: checked, ok, corrected, rejected, and the kinds of error found.
