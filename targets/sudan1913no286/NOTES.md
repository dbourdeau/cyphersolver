# The Governor-General’s office to Stack, 16 May 1913

Status: in progress. This entry records a key reconstructed from an adjacent clear copy. It does not claim an independent reading.

The [Abbas Hilmi II papers](https://n2t.durham.ac.uk/ark:/32150/t1mh128nf091.html) preserve the enciphered telegram and a separate contemporary clear copy. The clerks supplied the plaintext. Daniel Bourdeau and an AI reader identified the pair in the [Durham survey](https://github.com/dbourdeau/cyphersolver/tree/main/research/sweep_2026-11-15_wave15_arabic2), lead 2900. Andrew Beling and AI agents recovered the reciprocal exchanges by comparing the two witnesses. Sol high is an AI model used for the independent image checks. The originals are held by Durham University Library and credited to the Mohamed Ali Foundation. The frame numbers below start at zero.

| Message | Enciphered copy | Clear copy |
| --- | --- | --- |
| 286, Governor-General’s office at Erkowit to Stack in Cairo, 16 May 1913 | HIL/65/148, upper centre on [frame 41](https://iiif.durham.ac.uk/manifests/trifle/32150/t1/mh/12/t1mh128nf091/canvas/t1txg94j137r) | HIL/65/153, upper left on [frame 42](https://iiif.durham.ac.uk/manifests/trifle/32150/t1/mh/12/t1mh128nf091/canvas/t1txw42nk54n) |

## The correction

Daniel Bourdeau drew attention to the third letter of the group originally transcribed as xtgxn. In the [cipher](ciphers/286.txt) the descender is straight, unlike the returning loop of g in bgtmx. The independent AI reader also read q. The [clear copy](clear/286.txt) gives *land*, establishing the corresponding d value. This adds d/q to the reciprocal table. The sign was position 37 in the original transcription and is position 38 once the b in group 4 is counted. Both the original g and the later q are preserved in the [recheck](evidence/recheck.txt).

The first experiment fitted ten swaps to the last 24 letters. With g the fit gave 22/24. With q it gives 23/24. The earlier 16-letter comparison still scores 14/16 by longest common subsequence. The best of 2,000 shuffled tables scores 9 under each version. The change was made after comparison, so it is not a new prediction. Adding c/z after the initial comparison gives [twelve pairs](key.tsv). The two unused letters j and k remain unassigned.

The [literal output](decryptions/286.txt) gives seven of nine words exactly on the revised 50-letter reading. The [marked edition](reading_286.md) identifies the two words that need the clerks’ clear copy. The generic replay counts the initial Z and folds i/j in *iust*, giving 9/10. The English validation returns **too short**. The first Z may be padding. It has an ordinary key value and no dedicated null is established.

## Four versions of the same run

The unchanged [first-pass record](../sudan1913/evidence/first-input.json) has 49 letters. With the original g and eleven swaps it gives 3/9 exact words. Correcting q and adding d/q gives 4/9. A [fresh image reading](evidence/COLD_GLYPHS.tsv) before opening the key identifies a b in group 4 and again reads q in group 8. This gives 50 signs in ten groups and restores the s in *inspected*, still with an incorrect final letter. In the [later comparison](evidence/ADJUDICATED_GLYPHS.tsv), q and o in group 5 complete *inspected* and *government*. Reading n in group 9 yields *Bagtir*. The updated suffix has 24/24 matches. Those last three changes follow inspection of the clear counterpart. They are retrospective and carry no new test claim.

## Transcription doubts

- Group 2 (second sign) - read: g - checked: image, decode, transcription. The bottom stroke returns in a loop. The alternative q would change the name.
- Group 4 (joined letters) - read: ltbfu - checked: image, decode, transcription. A loop and bow between t and the separate descending f resemble the two b forms in group 3. The earlier reading ltfu loses the s in inspected.
- Group 5 (final two letters) - read: qo - checked: image, decode, transcription. The descending stroke has no clear return loop. The last sign is a closed oval. The alternative gs gives ob where the clear copy implies dg. The choice was made after seeing the clear copy.
- Group 6 (second and third signs) - read: wu - checked: image, decode, transcription. The linked humps are also compatible with uv. The v/w exchange depends on this choice.
- Group 8 (third sign) - read: q - checked: image, decode, transcription. The straight downstroke supports q over g and gives land instead of lano.
- Group 9 (fourth sign) - read: n - checked: image, decode, transcription. Two low rises with a trailing hook resemble n in groups 3, 8 and 10. The alternative m gives Baghir. The copy favors Bagtir and influenced this decision.
- HIL/65/153 (names) - read: Hewnson and Bagtir - checked: image, decode, transcription. The first has an undotted hump and the second a small terminal upright. Hewison and Bagtis remain alternatives.

## Remaining gaps

- Two words - blocker: workable. The clerk’s spellings differ from the literal output and could be checked against another copy.
- Unassigned letters - blocker: too-short. Neither j nor k appears in the observed cipher.

## Replication

Run `python3 -IB replay.py` and `python3 -IB recheck.py` here. The latter uses the [original December 6 routine](../sudan1913/verification/key_test.py), preserved once in the companion dossier. Its earlier unsuccessful February 1914 transfer remains recorded there. From the repository root run `python3 docs/_replay.py sudan1913no286 --check` and `python3 docs/_validate.py sudan1913no286`. The two May alphabets have no observed letter pair in common.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Governor-General’s office to Stack, 16 May 1913](https://www.ww1ciphers.com/m/4403). His record gives no running text to count. Not measured against our own text: there is none of this message, or it does not align. State kept.
