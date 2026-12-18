set -eu
if [ "$(uname -s)" = Darwin ]; then
 c++ -std=c++17 -O3 -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" search.cpp -o search
else
 c++ -std=c++17 -O3 search.cpp -o search
fi
if [ "$(uname -s)" = Darwin ]; then
 c++ -std=c++17 -O3 -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" imprint.cpp -o imprint
else
 c++ -std=c++17 -O3 imprint.cpp -o imprint
fi
