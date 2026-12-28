# crops.sh "folder leaf region width out" ... : Kassel crops at 10 s, with the page download paused meanwhile
touch pause_orka; trap 'sleep 10; rm -f pause_orka' EXIT
for a in "$@"; do sleep 11; python -I scripts/hiw.py $a; done
