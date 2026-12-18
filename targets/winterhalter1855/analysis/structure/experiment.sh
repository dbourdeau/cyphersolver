set -eu
if [ "$(uname -s)" = Darwin ]; then
 c++ -std=c++17 -O3 -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" fields.cpp -o fields
else
 c++ -std=c++17 -O3 fields.cpp -o fields
fi
python3 samples.py
for lang in en de fr; do
 (
  for sp in 0 1; do
   echo "control${lang}0
control${lang}4
photo0fn
photo4fn
wff0fn
wff4fn
photo0rn
photo4rn
photo4fs
photo4rs
photo0fn 7_
photo0fn 7#
photo0fn 34_
photo4fn 34_
photo4fn 43_ 34_
photo4fn 43# 34#
photo4fn 7_ 27_
photo4fn 7# 27# 34#
photo4fn 7# 34_ 43_
photo0fn 04m 31a 43d 23e
photo0fn 04c 31a 43r 23t 34e 13s
photo4fn 04m 31a 43d 23e
photo4fn 04c 31a 43r 23t 34e 13s" > "${lang}.tasks"
   for method in unique free; do
    ./fields "$lang$sp" 30 22000 "$method" < "${lang}.tasks" > "$lang$sp.$method.tsv"
   done
  done
 ) &
done
wait
