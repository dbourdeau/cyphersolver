set -eu
python3 positions.py
python3 prepare.py
python3 controls.py
if [ "$(uname -s)" = Darwin ]; then
 c++ -std=c++17 -O3 -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" probe.cpp -o probe
else
 c++ -std=c++17 -O3 probe.cpp -o probe
fi
for l in fr en de; do
 (
 echo test | ./probe "$l" "$l.ctrl" 8 30000 0 > "$l.test"
 for m in 0 1 2; do
  echo test | ./probe "$l" "$l.ctrl35" 45 39000 "$m" > "$l.test35-$m"
  for name in wff bas-photo; do
   ./probe "$l" "$name.txt" 22 31000 "$m" < hypotheses > "$l.$name-$m"
  done
 done
 ) &
done
wait
python3 accuracy.py
