#!/bin/zsh
# usage: crop.sh src out x0 y0 x1 y1   (pixels in the 2000 px image; uses macOS sips)
src=$1 out=$2 x0=$3 y0=$4 x1=$5 y1=$6
sips -c $((y1-y0)) $((x1-x0)) --cropOffset $y0 $x0 "$src" --out "$out" >/dev/null
