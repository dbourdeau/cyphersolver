# Urquhart, the Cyphral Distich: decryption

    O God uphold King Charls the second and
    Make him the supreme ruler of this land.

Rule and plaintext: Vals AI, 31 August 2026 (Claude Fable 5.1). Number i of each line is a word index into
Proquiritation i; take the first letter. The text to use is the Proquiritations as printed in the 1834 *Works*,
pp. 412-416. On the EEBO-TCP text of the 1653 edition, a different version, the rule fails (6 of 64).

Key output on the archive.org text of the 1834 *Works*, automatic word count, nothing corrected (`distich_two_texts.py`):

    ogodupholdkingchar[u]sthesecondand       position 19: l expected
    makehimthesupr[w]m[c]rulerofthisland     positions 15 and 17: e expected

61 of 64 letters are exact and the other three are one word off. Position 19 (church-man) and position 15
(parol-breaking) come right when the hyphenated compound counts as two words. Position 17 is not explained.
10,000 shuffles of the 32 paragraphs give at most 17 letters (mean 5.6).

Tried before, on the 1653 text only: page-index variants
and David Scheers's suggested variants (20 Oct 2026, `distich_scheers_variants.py`) score at chance.
