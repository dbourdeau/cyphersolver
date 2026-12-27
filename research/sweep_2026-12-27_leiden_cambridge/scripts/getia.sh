for i in westernmanuscripts01jamesuoft westernmanuscripts02jamesuoft westernmanuscripts0304jamesuoft catmanustjohscol00jamesuoft; do
[ -s txt/$i.txt ] || curl -s -L -m 120 -A "manuscript-research-script/1.0" -o txt/$i.txt "https://archive.org/download/$i/${i}_djvu.txt"; ls -la txt/$i.txt; sleep 2; done
