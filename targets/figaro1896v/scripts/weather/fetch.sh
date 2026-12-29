#!/bin/sh
# Daily weather of August to October 1896. usage: sh fetch.sh <folder>
# Sources: MeteoSwiss, climate stations, homogeneous series (open data); NOAA GHCN-Daily.
mkdir -p "$1/sw"; cd "$1" || exit 1
curl -s -m 100 -o g1896.csv.gz https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_year/1896.csv.gz &
curl -s -m 100 -o st.txt https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt &
curl -s "https://data.geo.admin.ch/api/stac/v1/collections/ch.meteoschweiz.ogd-nbcn/items?limit=100" | grep -o 'https://[^"]*_d_historical.csv' | sort -u > u.txt
xargs -P 8 -I{} sh -c 'f=$(basename {} .csv); curl -s -m 90 {} | awk -F";" "NR==1||/\.0[789]\.1896|\.10\.1896/" > sw/$f.csv' < u.txt
wait
