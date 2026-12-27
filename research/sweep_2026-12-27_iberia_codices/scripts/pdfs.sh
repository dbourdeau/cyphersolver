cd "$1"; UA="manuscript-research-script/1.0"
while read -r n d u; do curl -skL -m 110 -A "$UA" -o pdf/$n.pdf -w "$n %{http_code} %{content_type} %{size_download}\n" "$u"; sleep $d; done <<'L'
rylands83 5 https://ddd.uab.cat/pub/faventia/02107570v17n1/02107570v17n1p89.pdf
mlc93053 5 https://revistes.iec.cat/index.php/MLC/article/download/93053.003/142784/166216
mlc105654 5 https://revistes.iec.cat/index.php/MLC/article/download/105654.003/144710/170754
bibliasanisidoro 5 https://repositorio.sandamaso.es/bitstream/123456789/6470/1/01-La%20Biblia%20Visig%C3%B3tica%20de%20San%20Isidoro%20de%20Le%C3%B3n%20(conc.).pdf
cardena 5 https://riubu.ubu.es/bitstream/handle/10259.4/2094/0211-8998_n218_p033-048.pdf
codicologia 5 https://buleria.unileon.es/bitstream/handle/10612/14768/Codicologia.%20Primeras%20Jornadas%20Ciencias%20y%20Tecnicas%20Historiograficas_comp.pdf
uned 10 https://revistas.uned.es/index.php/ETFIII/article/download/21157/17993/44725
faventia 20 https://raco.cat/index.php/Faventia/article/download/46593/55370
boninas 20 https://raco.cat/index.php/MemoriasRABL/article/download/202471/298654/298800
ausa 20 https://raco.cat/index.php/Ausa/article/download/16382/16222/16306
misc 20 https://raco.cat/index.php/Miscellania/article/download/167679/219934/220017
L
for f in pdf/*.pdf; do pdftotext -layout $f ${f%.pdf}.txt; done; echo finished
