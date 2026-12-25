LOTS=('B1','B2','B3')
VOL='161'
PLACES=[
('067D.20','33?=h 37?=l','33=h 37=l','both copies'),
('067D.21','20?22','282','image: 282; et'),
('104G.1','25?','25','copy B: 25; se-pa-ra-te a-ra-ti-c-le'),
('104D.18','376? 10w?2','376 1082','copy B: bei Sinzendorff'),
('137D.8','für ...? Drlt?','Eur Chfl Drtl','copy B'),
('137D.14','16(8/0)','160','copy B: 160; p-le'),
('138G.7','5(8/0)','50','image: 50; di-se-m'),
('138G.11','25?2','22','image: 22; se-l-be-n'),
('138G.21','25?21','221','image and copy B: 221; e-ui-ti-er-en'),
('138D.2','für ...','Eur Chfl','copy B'),
('139G.1','1w?','18','sense; i-h-me'),
('141G.7','11(w/10)','118','copy B and sense; be-fe-r-de-ru-n-g'),
('143D.5','166?','166','copy B: 166; me-n-ag-er'),
]
pg=lambda a,b:[f'{i:03d}{z}' for i in range(a,b+1) for z in 'GD']
DOC=[('R16','16may1726-rescript','Rescript of the Elector Karl Albrecht to Mörmann, dated 16 May 1726 in the margin, first page (image 067 right); received original with the values written above the numbers',['067D']),
('N63','no63-25may1726','Draft no. 63 to the Elector, Vienna, 25 May 1726 (images 103 right-105 left)',['103D','104G','104D','105G']),
('N67','no67-29may1726','Postscript of draft no. 67 to the Elector, Vienna, 29 May 1726 (images 135 right-136 left)',['135D','136G']),
('N68','no68-ps','Postscript of draft no. 68 to the Elector, Vienna, between 29 and 31 May 1726 (images 137 right-141 left)',['137D']+pg(138,140)+['141G']),
('N69','no69-31may1726','Draft no. 69 to Count Törring-Jettenbach, Vienna, 31 May 1726 (images 141 right-144 right), in French',['141D']+pg(142,144))]
D8={'067D.m1','103D.m9','103D.m10','105G.6','135D.14','135D.m1','135D.m2','137D.m2','139D.m1','139D.m2','139G.16','104G.4','141D.m3','141D.m7','141D.m8','143D.m1','143D.m5','144D.6','144D.7'}
BAR=set()
