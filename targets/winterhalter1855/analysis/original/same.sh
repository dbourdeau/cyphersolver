set -eu
for l in fr en de; do
 (
  echo test | ./probe "$l" "$l.ctrl35" 45 39000 2 > "$l.equaltest"
  for name in wff bas-photo; do
   echo all | ./probe "$l" "$name.txt" 45 39000 2 > "$l.$name-equal"
  done
 ) &
done
wait
