"""Merge the overlapping crops into runs, once each. Tokens are the readers' own; '?' marks stripped; X?(...) -> UNK. Excluded: 'baroni' groups (declared in PREREG)."""
A={
'40r':["ndn r ss 7 ll pi p 8 u m ll pi ndn pi div","5 m e r","f h 7 pi div 6","7 h o r ll m ndn pi o 3 5 7 b m q 1 f sg +","7 h ss r ll m 11 ndn 3 div o m","h r ndn pi q 5 pi m h ndn r o pi UNK m","r div + b pi h 6","5 7 4 pi ss r 8 h 40","p pi h m 1 r 7 h o","h m f 3 div u 7 5 m h r q ss m","5 r b + q u m r b 11 4 pi h m"],
'41r':["h m ndn pi o 3 UNK m h ss r ll 3 + ndn m nup o 3 div pi nup r div 5 m q r UNK","ss pi h u sg b m f 7 pi 4 r u m","h0 UNK 7 h h0 o div m r 8 p u + 3 pi"],
'44r':["o m 4 f 6 pi 1 r UNK 7","div m q pi o pi 5 3 4 6 div pi q 8 5 pi h n pi 4 p ndn m ll r 7 pi","del b 7 m 4 pi"],
'16r':["sg 1 q m p div pi u q 6 L u pi lam L p pi h m h0 et 6 h b 11 5 q pi nup m","div pi nup u q pi y pi sg q r h0 g u 6 ndn hh pi B"]}
B={
'40r':["ndn c ss 7 ll pi p 8 u m ll pi ndn pi div","5 m e c","f h 7 pi div 6","7 h UNK c ll m ndn pi o 3 5 7 b m q 1 f 8 +","7 h ss c ll m 11 ndn 3 div o m","h c ndn pi q 5 pi m h ndn c o pi b m","c div + b pi h 6","5 7 4 pi ss c 8 h 40","p pi h m 1 c 7 h UNK","h m f 3 div u 7 5 m h c q ss m","5 c b + q u m c b 11 4 pi h m"],
'41r':["h m ndn pi o 3 b m h ss c ll 3 + ndn m nup o 3 div pi nup c div 5 m q c UNK","ss pi h u sg b m f 7 pi 4 c u m","h0 u ss 7 h h0 UNK div m c 8 p u + UNK pi"],
'44r':["ob m 4 f 6 pi 1 c UNK 7","div m q pi o pi h 3 4 6 div pi q 8 5 pi h n pi 4 p ndn m ll c 7 pi","del b 7 m 4 pi"],
'16r':["sg 1 q m UNK div pi u q 6 L u pi lam L UNK pi h m h0 UNK 6 h b 11 5 q pi nup m","div pi nup u q pi y pi sg q c h0 g u 6 ndn hh pi UNK"]}
