# Test: which Fagel code book opens Berkenrode's letters? Written 25 Dec 2026, before any group was looked up or counted

Known when this was written (seen on the image, not counted): B2 and A2 use nine kinds of mark (none, one stroke, two strokes, three strokes, caret, caron, bar, tilde, first figure struck through) and a dash after some groups. The first lines of book 1246 show other marks (none, two dots, two strokes, bar, ring, caron). So I expect 1246 to fail. From the place of the first groups I expect one-stroke 791 to be 'de'.

**Texts.** B2 = inv. 4241 scan 8R with clear copy 7R (13 Nov 1755), used to try books. B3 = inv. 4266 scans 2R, 3L, 3R, 4L with clear copy 1 and 2L (12 Feb 1756), kept back: it is only used on a book that has passed on B2.
Group = number + mark. The dash after a group is not part of the group.

**Step 1, coverage.** A book has an entry for a group only if the number stands in it with the same mark (two dots and two strokes count as the same only if the book does not have both). Pass: at least 90% of the groups of B2 have an entry.
**Step 2, order.** Each entry is compared with the clear copy. An entry matches a clear word if it is the word, begins it or is a part of it of two or more letters (spelling variants z/s, ij/y, c/k allowed). Score = longest run of groups in rising order of the clear text (each group on a word at or after the word of the group before), divided by the groups that have an entry of two letters or more.
Pass: score at least 60%, and above every one of 1000 controls.
**Control A** (1000): the same book with its values dealt out again at random among its groups. **Control B**: every number moved by +-1 to +-20 in the book.
**Step 3, held-out.** The same two pass marks on B3, with no change to the key file (its hash is written first).
A book that fails step 1 is not looked up further. A book passes only if all three steps pass.
If 1246 fails: the other books of about 1748-1758 (inv. 1240-1257), then a key rebuilt from B2 and B3.
