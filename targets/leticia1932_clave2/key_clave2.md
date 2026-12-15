# "Clave número 2" of the Ministerio de Guerra (GARV..2.3.1 f. 24r, with a worked example; f. 25r)

A transposition, no substitution. The clear (Spanish, no spaces) is written in rows of twenty letters; the last row is padded
(the examples pad from K: k, l, m ...). It is read off in pairs of columns: for columns 2k and 2k+1, go DOWN taking the letter in
column 2k + (r mod 2) of row r (r = 0 .. n-1), then UP taking column 2k+1 - (r mod 2) (r = n-1 .. 0). The ten pairs give the
whole grid, sent in groups of ten letters. Deciphering = the same path in reverse.

scripts/clave2.py implements it and checks itself against the example of f. 24r (assert).
Used in the file by Bogotá (Minguerra, 20 Oct - 17 Nov 1932) and by Rodríguez (No. 181, 14 Oct; No. 29 'Veintiocho grupos').
The 1931 alphabetic key of GARV..1.1.4 is the only key in that liasse (ff. 33r-46r checked: laws and decrees otherwise).
