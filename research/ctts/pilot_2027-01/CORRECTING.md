# Correcting a pilot project in CTTS

Correct **bands b01 and b02 only** (lines 1-6). Leave b03 and b04 alone: they are the test. Stop after 20 minutes.

Useful keys: F1 / F2 change image, F11 or Tab show signs grouped by type, F12 grid, F9 check lines, Esc save and quit.

In this order:
1. In the view by type (F11), find signs that sit in the wrong group and move them to the right one.
2. Merge two groups that are one sign; divide a group that holds two different signs.
3. Fix boxes: split a box holding two signs, join a sign cut in two, add a missed sign, delete stains and plain words.

Codes starting with `?`, and codes with `!split` or `!part`, are where the model was unsure: start there.
You need not fix everything. Do not use the known decipherment; judge by shape.
When you finish, say so and give the minutes spent. The changes are read from the saved project.

To start (PowerShell; change the last folder name for the other documents: `pilot_esp318`, `pilot_sabran`, `pilot_mercoeur`, `pilot_visconti`):

    Set-Location C:\Users\dbour\cypher\research\ctts\projects\pilot_saintluc\ctts; & ..\..\..\tools\jdk-21.0.13.1+2-jre\bin\java.exe -jar ..\..\..\tools\ctts-3.7.0.jar
