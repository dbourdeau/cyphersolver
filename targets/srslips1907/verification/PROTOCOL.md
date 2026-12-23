# Protocol, 22 December 2026, fixed before images 95, 97, 99-110, 130-139 were opened
Development: images 92, 93, 94, 96. Held out: every other cipher slip of the group (95, 97, 99-101, 103-110, 130-139).
Key: key.json, frozen (SHA-256 below). Transcription of the held-out slips is made from the images, then decoded by program.
Measure, once: mean letter-trigram log-probability (trained on Russian texts, orthography folded) of the decoded held-out words of 4 letters or more,
against 2000 keys made by permuting the plaintext values of the same table. Pass: above all 2000 controls.
Second count: share of held-out words of 4 letters or more that are a Russian word, a known surname form, a given name or a place, judged by the reader (model reading, not blind).
Names are "probable" unless the form is an ordinary Russian or Finnish name; doubtful words count as gaps.
