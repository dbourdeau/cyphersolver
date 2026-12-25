# Prior art: Mazzini to an unnamed correspondent ("Fratello"), 18 September 1869 (Catalogue #11066)

No published editorial reading exists in the *Edizione Nazionale* (which prints the three cipher groups as bare numbers, copied from Aurelio Saffi's manuscript transcript). During the maintainer review of issue `#3610` (`targets/mazzini1869bertani`, 24 December 2026), an AI review check for the maintainers tested the Carmagnola chorus key on catalogue `#11066` and reported that it yields `monteone`, `pal.`, and `cont.`, noting that the letter was not yet written up and that `monteone` remained unidentified.

| source | query | result |
|---|---|---|
| Edizione Nazionale, vol. LXXXVIII pp. 181-182 | letter VMMMDCCCCXCVII | "Inedita. Da una copia, di pugno di Aurelio Saffi"; cipher groups printed bare without decoding |
| Cyphersolver issue `#3610` (`24 Dec 2026`, maintainer review) | catalogue `#11066` | First tested the Carmagnola key on `#11066`, obtaining `monteone`, `pal.`, `cont.`, and noted it was not yet written up |
| Cyphersolver `targets/mazzini1869bertani` (`warrofua`, issue `#3610`; Hasan Aktürk, issue `#2778`) | Carmagnola chorus key | Established the exact same verse-index key (lines 1-6) on Mazzini's 26 Aug 1869 letter to Bertani and 20 Jul 1866 letter |
| Cyphersolver `origin/main` & PRs (`git grep 11066`, `gh pr list`) | `11066`, `VMMMDCCCCXCVII`, `1869-09-18` | No target folder or PR exists prior to this write-up |
