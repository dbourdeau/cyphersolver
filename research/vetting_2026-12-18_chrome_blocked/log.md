# Log, Chrome vetting of bot-walled leads, 18 Dec 2026

Route: Claude in Chrome, one tab, closed at the end. Spanish VPN noted by the earlier PARES pass.

- PARES (2700, 2701): opens with no check. Images fetched in-page with ViewImage.do (dbCode from the show page): 6063091 = 34038800, 5612014 = 34039903, 5596134 = 34039700, 5608534 = 34039821.
  PARES quick search (`catalogo/find?nm=&texto=`) finds nothing for the 1942 record (Argensan, Silloy, shelfmark); id 4026078 from the APE link is the fonds MONTEALEGRE DE LA RIVERA, not the unit.
- Archives Portal Europe (1942, 1964, 1965): Cloudflare "Verify you are human" checkbox. Not clicked.
- Gotha DHB (3985): mod_repudiator proof-of-work stayed on "Solution found! Verifying..." for 40 s plus a reload; only a Continue button left, not clicked.
- Alvin (3998): Anubis check cleared by itself (about 6 s). Viewer opens from the previewImage link; the page can read the IIP server directly:
  `/iipsrv/iipsrv.fcgi?FIF=/mnt/data/alvin/jp2/<first3>000/<4th digit>00/alvin-record_<id>-ATTACHMENT-<nnnn>.jp2&WID=2000&CVT=jpeg` (record 263720, 802 images).
- szukajwarchiwach.gov.pl: opens in Chrome; search for Berczeny and Rakoczy finds no AP Poznan unit.
- ASF MAP (archiviodistatofirenze.cultura.gov.it): ERR_CONNECTION_TIMED_OUT in Chrome; the old beniculturali.it domain does not resolve.
- DigiVatLib: "No record match" for Vat.lat.14673.
- Finding: the earlier PARES pass saw no cipher in 5608534 from thumbnails; images 16-18 carry long sign runs (already catalogue 7099).
- Not done for 3998: images 345-347 and F 493 (568979); Riksarkivet Tolkade chifferbrev comparison.
