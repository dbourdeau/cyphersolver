cd /tmp/claude-0/s/285542918479/scratchpad/tool; mkdir -p ../sam/a18
for n in $(seq 380 499) $(seq 3 379); do k=$(printf %05d $n); timeout 90 python3 pf.py "https://images.lib.cam.ac.uk/iiif/MS-ADD-01846-000-$k.jp2/full/700,/0/default.jpg" ../sam/a18/$k.jpg; done
