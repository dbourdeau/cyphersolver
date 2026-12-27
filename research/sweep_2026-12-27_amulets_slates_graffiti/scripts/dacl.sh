#!/bin/bash
# fetch the OCR of every open DACL volume and print passages that call an inscription unread, one request at a time
for i in 1-part-2 7-part-1 9-part-1 9-part-2 10-part-1 10-part-2 11-part-1 11-part-2; do
 python ia.py dictionnaire-darcheologie-chretienne-et-de-liturgie-tome-$i 'ZZZZ'; done
for i in 12-1 13-1; do python ia.py dictionnaire-darcheologie-chretienne-et-de-$i 'ZZZZ'; done
echo done
