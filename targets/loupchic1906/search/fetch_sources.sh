#!/bin/sh
# Download the public sources the search was built from, into the current folder (run it inside search/).
set -e
# 20 French prose texts from Project Gutenberg (public domain) for the 5-gram model and the seven-letter word list
for n in 5158 13221 15112 17899 20246 22394 23567 26562 27625 29843 31628 34445 36011 40086 43535 44180 47527 50173 57270 72885; do
  curl -sSL -o fr$n.txt https://www.gutenberg.org/cache/epub/$n/pg$n.txt
done
# French surnames and first names with counts (data.gouv.fr, "Liste de prénoms et patronymes", Licence Ouverte)
curl -sSL -o pat.csv https://static.data.gouv.fr/resources/liste-de-prenoms-et-patronymes/20181014-162921/patronymes.csv
curl -sSL -o pre.csv https://static.data.gouv.fr/resources/liste-de-prenoms-et-patronymes/20181014-162752/prenom.csv
# Paris street names with their dates (opendata.paris.fr, "Dénominations des emprises des voies actuelles", ODbL)
curl -sSL -o voies.json 'https://opendata.paris.fr/api/explore/v2.1/catalog/datasets/denominations-emprises-voies-actuelles/exports/json?select=typvoie,prevoie,nomvoie,date_arret,siecle'
