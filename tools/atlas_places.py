"""Atlas letters from profiles.

Each profile document's free-text `route` ("Paris -> London", "Henri de Rohan, Valtellina -> Paris") is matched against
the gazetteer (docs/atlas.json "places" plus NEW_PLACES, with ALIASES); a document may instead carry
`places: {"from": <place>, "to": <place>}` with gazetteer names when the route names only people. The site build (docs/_build_site.py) calls sync() to add one atlas letter per such document
for every target whose letters are not drawn by hand, so the atlas follows the profiles without a manual step.

    python tools/atlas_places.py --gaps       # write-ups with no atlas letter, and the route ends that matched no place
    python tools/atlas_places.py              # sync docs/atlas.json now
"""
import json, re, sys, pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
ATLAS = ROOT / 'docs' / 'atlas.json'

# places added with the 25 Oct 2026 backfill (lat, lon); names are what the atlas shows
NEW_PLACES = {
    'Ocampo (Chihuahua)': [28.19, -108.37],  # camargo1908
    'Acapulco': [16.86, -99.88],
    'Actopan': [20.27, -98.94],
    'Colima': [19.24, -103.73],
    'Ciudad Victoria': [23.73, -99.15],
    'Zaragoza (Coahuila)': [28.5, -100.92],
    'Grocka': [44.67, 20.72],  # garachanine1876
    'Trabzon': [41.005, 39.72],  # alifuad1921d
    'Rehovot': [31.894, 34.812],  # bialik1929
    'Tel Aviv': [32.080, 34.780],  # bialik1929
    'Dülken': [51.253, 6.333],  # brand1905
    'Famagusta': [35.125, 33.941],  # azal1885
    'Cambridge': [52.205, 0.119],  # azal1885
    'Wuchang': [30.545, 114.305],  # codeb1901
    'Frontera, Tabasco': [18.533, -92.647],  # ramirez1924
    'Salt Lake City': [40.761, -111.891],  # wells1871
    'St. George, Utah': [37.108, -113.583],  # wells1871
    'Mérida': [20.967, -89.624],  # limantour1898 (Mérida, Yucatán)
    'Palma (Mozambique)': [-10.774, 40.473],  # ferreiragil1916
    'Weiden in der Oberpfalz': [49.677, 12.156],  # weiden1918
    'Malta': [35.899, 14.514],  # mazzini1854sceberras
    'Mitterteich': [49.95, 12.244],  # weiden1918
    'Počátky': [49.260, 15.240],  # dedera1916
    'Brixen': [46.716, 11.657],  # dedera1916
    'Königgrätz': [50.209, 15.832],  # malaise1866
    'Karlsruhe': [49.009, 8.404],  # gronovius1807
    'Tuxtepec, Oaxaca': [18.088, -96.125],  # delahuerta1924no134
    'San Francisco': [37.775, -122.419],  # galvan1923
    'Savona': [44.309, 8.477],  # fregoso1478, savona1478
    'Leiden': [52.160, 4.497],  # marischal1737hamilton
    'Matehuala': [23.653, -100.644],  # sanluis1879
    'Tehuacán': [18.462, -97.393],  # limantour1898
    'Lourenço Marques': [-25.966, 32.573],  # fazenda1917
    'Nova Goa': [15.499, 73.828],  # fazenda1917
    'Bolama': [11.577, -15.476],  # guine1917
    'Bissau': [11.861, -15.598],  # guine1917
    'Viana do Castelo': [41.693, -8.833],  # interior1911
    'Chaves': [41.74, -7.471],  # interior1911
    'Vila Real': [41.301, -7.744],  # interior1911
    'Palma, Mozambique': [-10.774, 40.473],  # palma1916
    'Gerês': [41.73, -8.162],  # rocha1916
    'Coimbra': [40.206, -8.42],  # rocha1916
    'Bafatá': [12.172, -14.658],  # bafata1934, bafata1935
    'Cape Verde': [14.918, -23.509],  # colonias1916 (Praia)
    'Angola': [-8.838, 13.234],  # colonias1916 (Luanda)
    'Macau': [22.199, 113.544],  # colonias1916
    'Portuguese Guinea': [11.577, -15.476],  # colonias1916 (Bolama)
    'Suzana': [12.255, -16.434],  # suzana1935
    'Beja': [38.015, -7.863],  # evora1913
    'Santarém': [39.236, -8.685],  # evora1913
    'Nogales': [31.308, -110.942],  # tamez1920 (Nogales, Sonora)
    'Marion, Wisconsin': [44.671, -88.889],  # laubenstein1908
    'Appleton, Wisconsin': [44.262, -88.415],  # laubenstein1908
    'Morelia': [19.703, -101.192],  # morelia1878
    'Tampico': [22.255, -97.868],  # tamaulipas1882
    'Laredo': [27.476, -99.516],  # tamaulipas1882 (Nuevo Laredo side)
    'Túxpam': [20.956, -97.406],  # aguilar1915b (Tuxpan, Veracruz)
    'Tepic': [21.504, -104.895],  # escudero1878, marquez1879
    'Orizaba, Veracruz': [18.85, -97.1],  # leon1922
    'Tarragona': [41.119, 1.245],  # gobernacion1873dec10
    'Torgau': [51.56, 13.006],  # saxonyoran1561
    'Kusel': [49.539, 7.404],  # rech1913
    'Breda': [51.589, 4.776],  # oransaxony1561oct
    'La Ascensión': [31.093, -107.996],  # noriega1908
    'Palomas': [31.78, -107.62],  # sapien1908 (Puerto Palomas, Chihuahua)
    'Epernay': [49.04, 3.96],  # mazfouquet1652
    'Ottawa': [45.421, -75.697],  # knutsford1890
    'Sicily': [37.5, 14.0],  # ibarra1592
    'Cuernavaca': [18.924, -99.222],  # diaz1901
    'Monroe, New York': [41.331, -74.187],  # breen1907
    'Veracruz': [19.19, -96.134],  # aguilar1915
    'Jalapa': [19.541, -96.927],  # aguilar1915
    'Marienbad': [49.965, 12.701],  # scherer1905: telegram of 1905
    'Maastricht': [50.849, 5.688],  # crommon1672: the States' deputies at Maastricht, 27 June 1672
    'Majorca': [39.570, 2.650],  # nucheze1662: Nuchèze off Majorca, April 1662
    'San Andrés Tuxtla': [18.449, -95.213],  # delallave1911: telegram of 6 May 1911
    'Athens': [37.984, 23.728], 'Chania': [35.514, 24.018], 'Ioannina': [39.664, 20.852],  # dioikitikon1925: governors' telegrams to the Prime Minister, 1928-29
    'Alexandroupolis': [40.846, 25.874], 'Preveza': [38.957, 20.751], 'Kastoria': [40.519, 21.269], 'Heraklion': [35.339, 25.133],  # dioikitikon1925
    'Camargo (Chihuahua)': [27.667, -105.167], 'Ciudad Jiménez': [27.13, -104.92],  # dieguez1917
    'San Luis Potosí': [22.152, -100.976],  # escontria1902: Governor Escontría's telegram of 28 Jan 1902
    'Manzanillo, Cuba': [20.343, -77.117],  # toreno1897, campos1897: telegrams of January 1897
    'Santiago de Cuba': [20.021, -75.829],  # toreno1897
    'Sancti Spíritus': [21.930, -79.443],  # toreno1897
    'Ciego de Ávila': [21.840, -78.762],  # toreno1897
    'Cienfuegos': [22.146, -80.436],  # toreno1897
    'Zurich': [47.3769, 8.5417],  # marinus1641: Carl Marinus, Swedish resident at Zurich, 1641
    'Dillenburg': [50.7417, 8.2869],  # nassau1525: Wilhelm of Nassau-Dillenburg, letters of 1523 and 1525
    'Lampazos': [27.025, -100.506],  # guerra1913: Lampazos de Naranjo, Nuevo León, telegram of 22 Nov 1913
    'Trinidad, Cuba': [21.802, -79.984],  # patino1866: Patiño's telegram no. 31, 3 Jan 1866
    'Havana': [23.136, -82.359],  # patino1866: the Superior Civil Governor, Estación de Gobierno
    'Iguala': [18.3448, -99.5397],  # maiocotte1920: Maycotte's telegram No. 12 from Iguala, 24 Apr 1920
    'Chilpancingo': [17.5514, -99.5006],  # maiocotte1920: Obregón at Ciudad Bravos (Chilpancingo)
    'Lugano': [46.0, 8.95],  # mazzini1870
    'Bern': [46.95, 7.45],  # polyak80263, polyak80264
    'Glückstadt': [53.79, 9.43],  # pentz1630
    'Bärn': [49.8, 17.44],  # dorotheum1903 (Moravský Beroun)
    'Lida': [53.89, 25.3],  # xviarmy1921
    'Slonim': [53.09, 25.32],  # xviarmy1921
    'Sevastopol': [44.62, 33.53],  # karmen1922
    'Novorossiysk': [44.72, 37.77],  # karmen1922
    'Chihuahua': [28.635, -106.089],  # pesqueira1917
    'Ciudad Juárez': [31.739, -106.487],  # ballesteros1908: Ciudad Juárez, Chihuahua, on the border
    'Puebla': [19.04, -98.2],  # melendez1912
    'Zamora, Michoacán': [19.99, -102.28],  # felicista1922
    'León, Guanajuato': [21.12, -101.68],  # felicista1922
    'Irapuato': [20.68, -101.35],  # felicista1922
    'Matamoros': [25.87, -97.5],  # reyes1890
    'Mier': [26.43, -99.15],  # reyes1890
    'Quintana Roo': [19.6, -88.0],  # reyes1902
    'Nenagh': [52.862, -8.197],  # nenagh1921
    'Newport, Co. Tipperary': [52.711, -8.406],  # nenagh1921
    'Tipperary': [52.473, -8.156],  # oxfords1921
    'Killenaule': [52.567, -7.672],  # oxfords1921
    'Grodno': [53.68, 23.83],  # karl12_1706_rehnskiold
    'Thessaloniki': [40.64, 22.94],  # orlyk1713
    'Empalme': [27.962, -110.813],  # estrada1916
    'Altona': [53.55, 9.935],  # hesse-steen1902
    'Reval': [59.437, 24.754],  # peter1721
    'Rio Grande City': [26.38, -98.82],  # almaraz1880
    'Pachuca': [20.101, -98.759],  # valdes1882
    'Saltillo, Coahuila': [25.423, -101.005],  # ortega1876
    'Linares, Nuevo León': [24.86, -99.565],  # monroy1869, cabanas1869
    'Pueblo Viejo, Veracruz': [22.18, -97.84],  # rocha1871jun
    'Querétaro': [20.593, -100.39],  # zenea1871
    'San Fernando, Tamaulipas': [24.848, -98.15],  # cabanas1869
    'Tula de Tamaulipas': [22.997, -99.717],  # ramirez1876
    'Guadalajara': [20.66, -103.35],  # villarreal1920
    'Tapachula': [14.905, -92.26],  # zertuche1920
    'Culiacán': [24.809, -107.394],  # zertuche1920
    'Kiel': [54.323, 10.123],  # dresden1913: S.M.S. Dresden, sent from Kiel to the Adriatic, radios Berlin through Neumünster, 10 Apr 1913
    'Ankara': [39.93, 32.86],  # alifuad1921: Ali Fuad's report from Moscow to Ankara, 1921
    'New Orleans': [29.951, -90.072],  # hyde1818: Hyde de Neuville at Washington to the consul at New Orleans, 26 Jan 1820
    'Qaen': [33.726, 59.184], 'Isfahan': [32.655, 51.668],  # kain1915: telegram from Kain (Qaen) to the German consulate at Isfahan, about 27 Jul 1915
    'Anklam': [53.856, 13.689],  # tocht1676: Van der Tocht at the headquarters near Anklam to Fagel, 21/31 Aug 1676
    'Bourg-sur-Gironde': [45.041, -0.559],  # colbert1650: relation dated Bourg, 12 Sept 1650
    'Mobile, Alabama': [30.695, -88.040], 'Atlanta, Georgia': [33.749, -84.388], 'Charleston, South Carolina': [32.776, -79.931], 'Tuscumbia, Alabama': [34.731, -87.703],  # maury1864: Maury at Mobile to Beauregard at Tuscumbia, 13 Nov 1864 (both places are on the telegram form)
    'Sanaa': [15.369, 44.191],  # hpbk1896: Yildiz Palace telegrams to the Yemen vilayet (seat at Sanaa)
    'Carillon': [43.842, -73.388],  # montcalm1758c: Montcalm at the camp of Fort Carillon (Ticonderoga), 1 Sep 1758
    'Eagle Pass': [28.709, -100.499],  # eaglepass1917: Mexican embassy, Washington, to the consul at Eagle Pass, Texas, 1917
    'Bombay': [18.975, 72.826], 'Calcutta': [22.573, 88.364],  # morier1808: Jones at Bombay to Minto, Governor General at Calcutta, 1808
    'Khartoum': [15.501, 32.560], 'Dongola': [19.165, 30.476],  # gordonmudir1884 (Gordon at Khartoum to the Mudir of Dongola, 1884)
    'Dublin': [53.349, -6.260],  # ormond1678: Ormond, Lord Lieutenant, at Dublin, 1678
    'Beijing': [39.904, 116.407],  # army1901: Fukushima in Peking, 1901
    'Stralsund': [54.309, 13.082],  # wackerbarth1717: the Saxon camp before Stralsund, November 1715
    'Münster': [51.962, 7.626],  # fuerstenberg1659: the dean Brabeck at Münster, July 1659
    'Taku': [38.970, 117.700], 'Hiroshima': [34.385, 132.455],  # army1901in: telegrams from Taku and Hiroshima, 1901
    'Białystok': [53.133, 23.164], 'Nieśwież': [53.222, 26.667], 'Kaunas': [54.899, 23.904],  # branicki1757 (Branicki's seat; the Radziwiłł seat; the Russian army's magazines, 1757)
    'Monzón': [41.910, 0.190], 'Palermo': [38.116, 13.361],  # gonzaga1542 (Charles V at Monzón, Ferrante Gonzaga viceroy of Sicily)
    'Múzquiz': [27.879, -101.517], 'Saltillo': [25.423, -101.005],  # coahuila1906 (Jefe Político at Múzquiz, the Governor of Coahuila at Saltillo)
    'Galeana': [24.826, -100.073],  # limantour1909: Reyes, governor of Nuevo León, at Galeana, July 1909
    'Baltimore': [39.290, -76.612], 'The Oaks': [33.540, -79.090],  # burr1808 (Burr at Baltimore; the Alston plantation on the Waccamaw, S.C.)
    'Leeuwarden': [53.201, 5.799], 'Heidelberg': [49.399, 8.672], 'Dorsten': [51.660, 6.966], 'Puerto Asís': [0.507, -76.496], 'Bogotá': [4.711, -74.072],  # nassau1620, hatzfeldt1641, leticia1932
    'San Antonio': [29.424, -98.494], 'Austin': [30.267, -97.743], 'Chicago': [41.878, -87.630],  # augur1874
    'Gualdo Tadino': [43.230, 12.784], 'Pavia': [45.185, 9.155], 'Rimini': [44.060, 12.566], 'Pesaro': [43.910, 12.913],  # barbavara1447 (Sforza at Pesaro, 1447)
    'Cusago': [45.448, 9.035], 'Abbiategrasso': [45.398, 8.918],  # visconti1446, visconti1447 (the Duke's residences, 1446-47)
    'Salamanca': [40.965, -5.664], 'Tordesillas': [41.500, -5.000], 'Worms': [49.632, 8.359], 'Bender': [46.83, 29.48], 'Estremoz': [38.844, -7.586], 'Elvas': [38.881, -7.163],  # Dudout PRs, Oct 2026
    'Monte Estoril': [38.705, -9.397], 'Oran': [35.697, -0.633], 'Bussaco': [40.3775, -8.3692], 'Sintra': [38.7876, -9.3906],  # Portuguese royal telegrams 1903-10
    'Martinique': [14.602, -61.071],  # Fort-Royal (Fort-de-France), seat of the governor and intendant of the Windward Islands
    'Mexico City': [19.433, -99.133],  # US legation, Ellis 1836-39
    'Monterrey': [25.671, -100.309],  # Madero family, 1910 (madero1910)
    'Camargo': [26.316, -98.833],  # canales1878: Camargo, Tamaulipas, on the Rio Grande
    'Batavia': [-6.13, 106.81],  # batavia1800: Batavia (today Jakarta), seat of the Governor-General
    'Buitenzorg': [-6.597, 106.8], 'Willemstad': [12.105, -68.933], 'Paramaribo': [5.852, -55.204],  # kolonien1872
    'Fürstenau': [49.664, 9.003],  # Schloss Fürstenau, Michelstadt (Odenwald)
    'Montevideo': [-34.906, -56.191],  # machain1878
    'Potsdam': [52.391, 13.065], 'Emmerich': [51.835, 6.245], 'Lyon': [45.764, 4.836], 'Prague': [50.088, 14.42], 'Breslau': [51.11, 17.03], 'Danzig': [54.35, 18.65],
    'Moscow': [55.756, 37.617], 'Shanghai': [31.23, 121.47], 'Nagasaki': [32.75, 129.87], 'Toledo': [39.857, -4.024],
    'Bologna': [44.494, 11.343], 'Fontainebleau': [48.404, 2.701], 'Marly': [48.869, 2.094], 'Nancy': [48.692, 6.184],
    'Valencia': [39.47, -0.376], 'La Rochelle': [46.16, -1.151], 'Reims': [49.258, 4.032], 'Chenonceau': [47.325, 1.07],
    'Cambrai': [50.176, 3.235], 'Alessandria': [44.913, 8.615], 'Montauban': [44.018, 1.355], 'Beaupréau': [47.204, -0.988],
    'Alcalá de Henares': [40.482, -3.364], 'Desenzano': [45.469, 10.537], 'Chur': [46.85, 9.532], 'Iași': [47.158, 27.601],
    'Lwów': [49.842, 24.032], 'Belgrade': [44.787, 20.457], 'Perpignan': [42.699, 2.895], 'San Germano': [41.49, 13.832],
    'Badajoz': [38.879, -6.97], 'Niort': [46.323, -0.459], 'Castets': [43.882, -1.144], 'Saint-Quentin': [49.848, 3.287],
    'Saint-Aignan': [47.269, 1.376], 'Châlons': [48.957, 4.363], 'Brouage': [45.862, -1.069], 'Randan': [46.017, 3.355],
    'Hof': [50.313, 11.912], 'Monaco': [43.733, 7.417], 'Basle': [47.559, 7.588], 'Bolton Castle': [54.322, -1.954],
    'Greenwich': [51.477, 0.0], 'Nonsuch': [51.35, -0.235], 'Dorking': [51.232, -0.331], 'Jargeau': [47.863, 2.128],
    'Béziers': [43.344, 3.216],
    'Saumur': [47.26, -0.077], 'Angers': [47.473, -0.554], 'Strasbourg': [48.573, 7.752], 'Noirmoutier': [47.0, -2.25],
    'Sondrio': [46.17, 9.872], 'Compiègne': [49.418, 2.826], 'Agen': [44.203, 0.616], 'Landriano': [45.311, 9.26], 'Locate': [45.351, 9.226],
    'Jackson, Mississippi': [32.299, -90.185], 'Richmond, Virginia': [37.541, -77.436], 'Manassas': [38.751, -77.475],
    'Montréal': [45.5017, -73.5673],  # Vaudreuil 1760, last seat of the governor of New France
    'Lima': [-12.046, -77.043], 'Valparaíso': [-33.047, -71.613], 'Rio de Janeiro': [-22.907, -43.173], 'Buenos Aires': [-34.604, -58.382], 'Cayenne': [4.922, -52.313],  # open catalogue letters
    'Regensburg': [49.013, 12.102], 'Wolfenbüttel': [52.162, 10.537], 'Antwerp': [51.219, 4.402], 'Darmstadt': [49.873, 8.651], 'Münster': [51.962, 7.626],
    'Leszno': [51.8457, 16.5753], 'Sárospatak': [48.3188, 21.5683], 'Tortosa': [40.812, 0.521], 'Almazán': [41.486, -2.531],
    'Nanjing': [32.060, 118.797], 'Lhasa': [29.652, 91.172],  # nanking1930: Nanking to the Dalai Lama at Lhasa, 1930
    'Kaiserswerth': [51.301, 6.736],  # breant1673: Réveillon's French garrison at Kaiserswerth, 1673-74
    'Manila': [14.5995, 120.9842], 'Fort Leavenworth': [39.3558, -94.9170],  # mauborgne1915: Manila to the Army Signal School, 1915
    'Amiens': [49.894, 2.296],  # acciaiuoli1513: the French court at Amiens, October 1513
    'Utrecht': [52.091, 5.122],  # dumas1777: Dumas's first report to the Committee, dated from Utrecht, 30 April 1776
    'Great Barrington, Massachusetts': [42.196, -73.362], 'Canaan, Connecticut': [42.027, -73.329],  # briggs1905: postcard postmarked Great Barrington to Briggs at Canaan, 12 Aug 1905
    'Celaya': [20.5235, -100.8157],  # obregon1923: Obregón at Celaya, Guanajuato, to Serrano in Mexico City, 14 Nov 1923
    'Agua Prieta': [31.3267, -109.5480],  # calles1916: Calles at Agua Prieta, Sonora, to Obregón at Ciudad Juárez, 10 May 1916
    'Ciudad Juárez': [31.6904, -106.4245],  # calles1916, carranza1916, gonzalez1916: Obregón's headquarters in May 1916
    'Oaxaca': [17.0732, -96.7266],  # castro1916: Castro at Oaxaca
    'Durango': [24.0277, -104.6532],  # gonzalez1916: the governor's telegram No. 8 to Obregón, 8 May 1916
    'Quebec': [46.81, -71.21],  # carleton1782
    'Vancouver': [49.261111, -123.113889],  # vancouver1916, Canadian Geographical Names Database JBRIK
    'Sorel': [46.04, -73.11],  # carleton1782 (Haldimand, 16 Mar 1782)
    'Tacubaya': [19.402, -99.187], 'Amecameca': [19.124, -98.766], 'El Oro': [19.801, -100.131], 'Chalco': [19.262, -98.897],  # especial1918
    'Sabinas Hidalgo': [26.505, -100.182],  # hernandez1891
    'Menlo Park': [40.565, -74.337],  # edison1880insull (New Jersey)
    'Deutschlandsberg': [46.8133, 15.2167],  # deutschlandsberg1901: postcard posted at Deutsch-Landsberg, 29 July 1901
}
# words in a route that stand for a gazetteer place
ALIASES = {
    'Glueckstadt': 'Glückstadt', 'Hannover': 'Hanover', 'Whitehall': 'Westminster', 'St Germain': 'Saint-Germain-en-Laye', 'Pall Mall': 'London',
    'Charing Cross': 'London', 'Coire': 'Chur', 'Jászvásár': 'Iași', 'Lwow': 'Lwów', 'Lemberg': 'Lwów', 'Valtellina': 'Sondrio',
    'Agenais': 'Agen', 'Gergeau': 'Jargeau', 'Chalons': 'Châlons', 'Guyenne': 'Bordeaux', 'Basel': 'Basle',
    'Landriano': 'Landriano', 'Locate': 'Locate', 'Gdańsk': 'Danzig', 'Wrocław': 'Breslau', 'Bratislava': 'Pozsony',
    'Pressburg': 'Pozsony', 'Constantinople': 'Constantinople', 'Istanbul': 'Constantinople', 'Leghorn': 'Pisa',
}
MONTHS = {m: i for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'], 1)}


def gazetteer(at):
    names = dict(at['places'])
    for k, v in NEW_PLACES.items(): names.setdefault(k, v)
    return names


def place_in(text, names):
    """First gazetteer place named in a free-text route end, skipping titles such as 'duc de Nevers'."""
    words = {**{n: n for n in names}, **{a: p for a, p in ALIASES.items() if p in names}}
    best = None
    for w, p in words.items():
        for m in re.finditer(r'(?<![\w-])' + re.escape(w) + r'(?![\w-])', text):
            before = text[max(0, m.start() - 8):m.start()].lower()
            if re.search(r"(duc|duke|comte|count|sieur|seigneur|marquis|prince|bishop|archbishop|cardinal|dame|madame)\s+(de|d'|of)\s*$", before):
                continue
            if best is None or m.start() < best[0]: best = (m.start(), p)
    return best[1] if best else None


def ends_of(d, names):
    """(from, to) places of a document: its `places` field if set, else both ends of its free-text `route`."""
    pl = d.get('places') or {}
    if pl.get('from') and pl.get('to'): return pl['from'], pl['to']
    ends = re.split(r'\s*(?:->|→)\s*', str(d.get('route') or ''))
    if len(ends) != 2: return None, None
    a, b = place_in(ends[0], names), place_in(ends[1], names)
    return (a, b) if a and b and a != b else (None, None)


_MONTH = (r'(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|'
          r'aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b\.?')
_DATED = re.compile(
    rf'\b(?:(\d{{1,2}})\s+({_MONTH})|({_MONTH})(?:\s+(\d{{1,2}})\b)?)(?:,?\s+(\d{{4}})\b)?'
)


def _day_position(y, month, day):
    """Use the recorded civil date for ordering, without converting calendar styles."""
    try:
        elapsed = (date(y, month, day) - date(y, 1, 1)).days
    except ValueError:
        return y + 0.5
    # Two decimal places can round the last day into the following year.
    return round(y + elapsed / date(y, 12, 31).timetuple().tm_yday, 4)


def year_of(doc):
    y = doc.get('year')
    if not isinstance(y, int): return None
    d = str(doc.get('date') or '').strip().lower()
    iso = re.match(r'(\d{4})-(\d{2})-(\d{2})\b', d)
    if iso:
        year, month, day = map(int, iso.groups())
        if year == y:
            return _day_position(y, month, day)
    # Keep the start of a range unless the profile year selects a later date
    # (e.g. a December dispatch received in January). A single Old Style date
    # may use a different year from the profile: keep its recorded month and day.
    dates = _DATED.findall(d)
    if dates:
        day1, month1, month2, day2, _ = next(
            (m for m in dates if not m[4] or int(m[4]) == y), dates[0])
        return _day_position(y, MONTHS[(month1 or month2)[:3]], int(day1 or day2 or 15))
    # Older catalogue entries use spellings such as "28 Novembris".
    m = re.search(r'\b(\d{1,2})\s+([a-z]{3})', d)
    if m and m[2] in MONTHS:
        return _day_position(y, MONTHS[m[2]], int(m[1]))
    for prefix, month in MONTHS.items():
        if re.search(r'\b' + prefix, d):
            return _day_position(y, month, 15)
    return y + 0.5


def profiles():
    for f in sorted((ROOT / 'targets').glob('*/profile.json')):
        try: yield f, json.loads(f.read_text(encoding='utf-8'))
        except ValueError: continue


def sync(pages=None):
    """Rewrite the profile-generated letters of docs/atlas.json. Hand-drawn letters (no "src") are kept, and a target
    with any hand-drawn letter gets no generated ones. Returns (letters added, places added)."""
    at = json.loads(ATLAS.read_text(encoding='utf-8')); names = gazetteer(at)
    if pages is None:
        pages = {p['slug']: p for p in json.loads((ROOT / 'docs' / 'pages.json').read_text(encoding='utf-8'))}
    hand = [l for l in at['letters'] if l.get('src') != 'profile']
    drawn = {l['slug'] for l in hand}; gen = []; used = set()
    for f, p in profiles():
        slug = f.parent.name
        if slug not in pages: slug = slug.replace('_', '-')   # page slugs use '-' where folders use '_' (paets1673_feb)
        if slug not in pages or slug in drawn: continue
        for d in p.get('documents') or []:
            a, b = ends_of(d, names); y = year_of(d)
            if a in names and b in names and y:
                gen.append({'slug': slug, 'doc': d.get('id', ''), 'year': y, 'date': d.get('date', ''), 'from': a, 'to': b,
                            'st': pages[slug]['st'], 'label': pages[slug]['label'], 'src': 'profile'})
                used |= {a, b}
    used |= {c for l in hand for c in (l['from'], l['to']) if c in names}   # a hand-drawn letter may name a place only NEW_PLACES has
    added = sorted(k for k in used if k not in at['places'])
    for k in added: at['places'][k] = names[k]
    at['letters'] = hand + sorted(gen, key=lambda l: (l['year'], l['slug']))
    ATLAS.write_text(json.dumps(at, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return len(gen), len(added)


def gaps():
    at = json.loads(ATLAS.read_text(encoding='utf-8')); names = gazetteer(at)
    pages = {p['slug'] for p in json.loads((ROOT / 'docs' / 'pages.json').read_text(encoding='utf-8'))}
    drawn = {l['slug'] for l in at['letters']}
    miss = sorted(pages - drawn)
    print(f'{len(miss)} write-ups with no atlas letter:'); print('  ' + ' '.join(miss))
    for f, p in profiles():
        for d in p.get('documents') or []:
            r = str(d.get('route') or '')
            if f.parent.name in miss and r and not d.get('places'):
                ends = re.split(r'\s*(?:->|→)\s*', r)
                bad = [e for e in ends if not place_in(e, names)] if len(ends) == 2 else [r]
                if bad: sys.stdout.write(f'  {f.parent.name} {d.get("id")}: no place for {bad}\n')


if __name__ == '__main__':
    if '--gaps' in sys.argv: gaps()
    else: print('atlas letters from profiles: %d (new places %d)' % sync())
