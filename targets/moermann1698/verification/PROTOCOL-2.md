# Second protocol, 2026-12-24, written before any number of images 162-168 was copied
Images 162-168 (report from Vienna, 10 January 1699, "Brüssel den 23") were seen only on small contact sheets. They hold
many lines of numbers. Only 900-pixel images are on this disk; no request is made to the archive.
1. Two copyists (agents), told nothing of the key, the content or each other, copy the numbers of the spelled passages
   from enlarged crops; "?" for doubtful, "x" for unreadable.
2. The two copies are frozen by SHA-256 before the key is applied. No figure is changed after that for the test.
3. Key fixed: 1=z 2=y 3=x 4=w 5=u 6=t 7=s 8=r 9=q 10=p 11=o 12=n 13=m 14=l 15=k 16=i 17=h 18=g 19=f 20=e 21=d
   22=c 23=b 24=a; numbers above 24 inside a spelled run are passed over.
4. Unit: runs of 4 or more consecutive numbers, holding at least 4 numbers from 1 to 24.
5. Score: mean log-probability of letter pairs (model from German and Latin text not of this volume), copy A, then copy B.
   Controls: 47 other shifted/reversed alphabets and 200 shuffled alphabets (seed 1698), same runs. PASS if the key is
   above all 247 controls in both copies.
6. Words recognised are listed after the test and labelled probable; the count over all runs is given, with failures.
