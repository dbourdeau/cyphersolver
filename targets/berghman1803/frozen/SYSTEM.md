# Berghman / Council of the American Colonies cipher, 1803-1806: the system as fixed before decoding (25 Dec 2026)

Alphabet (25 letters, no j): a b c d e f g h i k l m n o p q r s t u v w x y z
Plain j is enciphered as i; the Dutch ij (written y or ÿ) is the one letter y. In the cipher text a written ÿ / ij is y.
Key word BEST. Enciphering: cipher = plain + shift, counted forward in the 25-letter alphabet, wrapping z -> a.
The shifts are B=2, E=5, S=18, T=19, i.e. the place of the key letter counting a=1 (a Vigenère square whose first row starts at b).
Deciphering: plain = cipher - shift.
Order: the key runs B, E, S, T, B, E, ... one key letter per letter of text (spaces, dots and colons take none).
Restart rule: the key starts again at B with the first cipher letter after any word in ordinary letters (clear text), after a number,
and at the start of each line of a list. Inside a run of consecutive cipher words (separated only by spaces, dots, colons,
commas or a line end) the key runs on from word to word.
Source of the restart rule: the slip signed vdK filed with letter No 28 (98C scan 97): "dat wanneer er tusschen de woorden, die
in cyffer geschreven zyn, een ander woord met ordinaire letters geschreven tusschen beide komt, ik het volgende cyfferwoord wederom
van boven af begonnen heb."
Proof before freezing (seen on the image, 98A scan 9, Berghman's own hand with the receiver's clear words above):
  fkxtg mgyfkkyp = deeze goederen (key B E S T B | E S T B E S T B : one run over two words)
  Entlnkl = Charles (key restarted after the clear word Heeren)
Transcription format (trans/*.txt): cipher words inside braces {..}; text outside braces is clear; lines starting ^ are interlinear
clear words of a receiver/clerk (not part of the letter); # starts a comment; ? is an unreadable cipher letter.
Counting (fixed now): a cipher word counts as READ when code/decode.py, from the settled transcription, gives a Dutch (or English,
or proper-name) word letter for letter, spellings of the time allowed. Words that come out only if one key letter is skipped or
repeated by the writer, or with one sign changed, are listed separately and NOT counted. Words with an unreadable sign are NOT counted.
