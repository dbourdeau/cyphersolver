#!/bin/bash
# fetch OCR of the older epigraphic corpora, one request at a time
for i in bub_gb_evsR_Zsad4QC_2 inscriptionschrt01lebl inscriptionschrt02lebl nouveaurecueilde00lebluoft inscriptioneshis00hbuoft earlychristianmo03alle earlychristianmo12alle ChristianInscriptionsInIrishV1 ChristianInscriptionsInIrishV2 pigraphieourecu00leurgoog; do python ia.py $i 'ZZZZ'; done
echo done
