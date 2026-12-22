# Protocol, trial 3: every filled letter table of the register 260610 (views 153-203) on the letter "Duplicat 2" (views 129-130 = 238)
Written before any table is applied. The author has seen the tables and the letter, and has seen that the small numbers run 1-37
and that no list of the register reaches the letter's codes (to 1928). No letter has been decoded.

Inputs, frozen: sheets/T01-T15.tsv (one fresh agent, neutral names, shuffled order, headings cut, purpose not told; a trace of the
name was left on two crops); letter_r1.txt (views 129-130, a fresh agent); letter_r2.txt is the check (second agent, view 238 in another hand + 130).
Views: T01=179 T02=157 T03=192 T04=171 T05=199 T06=162 T07=169 T08=187 T09=173 T10=201 T11=181 T12=165 T13=195 T14=175 T15=177.
View 153 (Christian Thomesen) has an empty grid: nothing to test. Added as a 16th table, not from the register: K3 (targets/krag1660/key.tsv, letters
under 100), because the letter is also a royal despatch to an envoy at the States General.

Rule, no freedom: numbers under 100 only; codes and clear words end a run. A number in an index column selects that row, kept until the next
index (row 1 at the start). Another number is the letter of the current row; if the row lacks it, it is a miss. Doubtful cells: first value.
Measure (one): for each table the mean over all trigrams inside runs of log P(third | first two), same Danish corpus and folding as trial 1,
a trigram with a miss counting -6. Statistic = the MAXIMUM over the 16 tables.
Control: 5000 draws; in each draw the letters of every row of every table are shuffled (K3: its values), and the maximum over the 16
shuffled tables is kept, so the number of tables tried is inside the control. Seed 260610.
Pass, all three: (a) true maximum above every one of the 5000 control maxima; (b) at most 10 % misses in the best table; (c) a fresh reader who
sees only the decode finds Danish words. Otherwise: no fit, stop, no cell changed, no second measure.
Power check, on made-up data: a Danish passage of the same run lengths, enciphered with each table by the same rule, must pass (a); if it does
not, a negative says nothing.
