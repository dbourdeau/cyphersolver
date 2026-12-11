# Wellcome IIIF resolution ceiling for MS.309 (checked 4 Dec 2026, Brisbane; 2026-12-03T15:00:56Z UTC)

Plain GET, no bot check met, scan b19695561_0099 (p.106, the K page with most k/l and de/g holes):
- info.json: width 3386, height 5250; no maxWidth or maxArea given.
- full/max/0/default.jpg: HTTP 200, 2,846,644 bytes, 3386 x 5250 px.
- full/5000,/0/default.jpg: HTTP 200, same 2,846,644 bytes, 3386 x 5250 px (the server does not upscale past the native size).
- full/pct:150/0/default.jpg: HTTP 200, same 2,846,644 bytes, 3386 x 5250 px.
- full/full/0/default.tif: HTTP 200 (served; same pixel size expected from info.json, not downloaded: size and disk).

Result: the native capture (3386-3393 px wide across the batch K scans) is the ceiling of the public IIIF service. The batch K second pass already used full size, so the 21 k/l and SIG+7/g holes cannot be re-looked at a higher resolution here. They need the volume or a new capture. The K figure stays 843/911 = 92.54% (second pass v1.0). A lossless TIFF of the same pixel size was not tried for these signs.
