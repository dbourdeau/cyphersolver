# Vetting the London reward notices

The [Cipherbrain transcription](https://scienceblogs.de/klausis-krypto-kolumne/2019/07/06/the-10000-pounds-cryptograms/) gives 39 dated paragraphs in this series. Count 11 messages with distinctive material. Each entry uses the date of the selected text. A recurring heading or a change in the amount alone does not justify a new entry. These are provisional readings of the printed characters from a secondary source. The sender may have used initials. No message here has a confirmed interpretation in the sources checked.

Count dated advertisements in article order, starting with 16 July 1879. For each hash, extract the paragraph text with BeautifulSoup get_text using a space separator and strip=True, collapse whitespace to single spaces, then hash the UTF-8 bytes. The source contains two paragraphs dated 3 March 1880. Keep them in order.

* Group paragraphs 1–5 and 8 together, then 6–7. Retain 9 separately for its added question.
* Group 10–12, 15–16 and 18–27 as variations of the porter passage. Paragraphs 13–14 share several shorter questions. Paragraph 17 adds different questions.
* Group 28–29 and 30–34 by their changing initial sequences. Retain 35 and 36 separately.
* Exclude 37–38. Norbert combined the masks in comment 2 to recover a book title. Paragraph 39 has a different structure and no such reading.

| ID | Issue | Ordinal | SHA-256 | Comparison |
|---|---|---|---|---|
| 10596 | 1879-07-16 | 1 | 61490af1018c217ba6edeea0557a044a9cede20476f36de2d5f588345feea3c6 | The four separated runs precede references to two June announcements. Group the July and August rearrangements and September corrections here. |
| 10597 | 1879-10-22 | 6 | d9f7e84e4fa0534e90f6648d09d14c1ab78d74d8d1e75d5a7e32e58037bd76b5 | A new question dominated by alternating M and E follows the recurring head. Hold the short November replacement with this entry. |
| 10598 | 1880-01-09 | 9 | 45c126cd6a9bc2e03a4116aec3978f709a531fe21225daeb7ca7a7b4979dbf29 | The added question between the July reference and the porter number introduces the MARTR sequence. |
| 10599 | 1880-01-22 | 10 | b2d013638015d0243c3a099f6ef12b5402d1264bb6d9f47765cf8b62b29662c1 | The long second sequence contains GETAST and a changed middle. Group the later isolated porter versions here, including the repeated March date. |
| 10600 | 1880-02-16 | 13 | adf8e3510bddef17430ece80cfbda3a813136aa1e56fd293ce478f9e4a6ba438 | Several questions share a WMBGJK ending and alternate with short responses. Treat the February 18 rearrangement as a variant. |
| 10601 | 1880-02-23 | 17 | 80c69e043b9d1dbafd2f606347c6d872f403a4b15ca601ebdf788b49dbc40684 | New short groups after the cellar reference include a distinctive CYL ending. The final porter passage already occurs in the series. |
| 10602 | 1880-05-19 | 28 | 6829e8ab7ac87307b859aeddd53285defb072d04ba8ef78546bb854308b15ba4 | Five doubled letters in succession distinguish the new head. Group May 21 with it. |
| 10603 | 1880-05-24 | 30 | 7123260c201b559061848f63f4aa6435c358b1107fbffdffcbd04a8a7de5d121 | Two triple runs precede doubled groups. Keep later permutations through June 22 together. |
| 10604 | 1880-12-27 | 35 | f19adbdf94e7c7439387384b528baecb11c88568ee73f4c6abc697fc4662a553 | An extended passage after the familiar header contains a triple E and a long final run with previously unseen material. |
| 10605 | 1881-01-01 | 36 | 2277accfe152876cbc091688879964501eb313375ce26d08731aa87475ed6015 | A sequence of related ASEL openings replaces the previous header. A short tail echoes the December ending. |
| 10606 | 1881-04-09 | 39 | 7dc124cadb1c5480a4b6d2525a56b0577d0864f1e6abdbf645a4c1224733111a | A single long question follows a much larger amount. It lacks the masks used in the two April notices with a published joint reading. |
