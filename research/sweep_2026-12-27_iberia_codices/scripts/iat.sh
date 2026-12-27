cd "$1"; shift
for id in "$@"; do sleep 11; curl -sL -m 100 -A "manuscript-research-script/1.0" -o $id.txt -w "$id %{http_code} %{size_download}\n" "https://archive.org/download/$id/${id}_djvu.txt"; done
