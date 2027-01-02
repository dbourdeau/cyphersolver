// Reproducible replay of historical numeric telegram ciphers, 1900s Mexican FAPECFT.
// Run: node cyphersolver_iberia_key_replay.mjs
// Use the Spanish alphabet A–Z with Ñ after N, numbered 1–27.
// For each numeric segment, plaintext number := offset minus ciphertext number,
// reduced modulo 27 with residue zero read as Z. Repeat the four offsets.
// Restart at a printed guion, punctuation marker, or transition from clear text.
// Keep phase through line/page wrapping within a segment. A gap can corrupt
// alignment, and these checks preserve literal results without emending them.
//
// UNM 6758 PDF pp4–6 / No.22 = published #5523. All runs on pp4–5 are
// transcribed below. PDF p6 preserves only the clear conclusion and signature.
// "DELMIOAMTERIOR" and "ALBANCORESCINDJRLO" are raw outputs. The sensible
// readings are "del mío anterior" and "al Banco rescindirlo". An irregular
// run before "seguro fracaso" yields "NOSOTDSDPHTY" from the present reading.
// Clear archival punctuation/context identifies the disputed bank contract.
//
// 6744 p22: QUEMAMA stands in the telegram itself (01 where 10 is needed).
// GDNERAL, UIAJE and VIW were slips of the first copy made for this replay;
// the page has 12, 18 and 13 (corrected 2 January 2027). The direction "vía La Quemada" also occurs in p29 in the
// next day's separate plain dispatch. p37 and coordinated p27 give Abitia's
// illness and arrangements for his journey.
// 6249 pp30–35 / No.474: examples are taken across all six parts.
// 6330 pp34–35 / SPD-864: all fixtures here lie inside the omitted Serrano
// quotation; the facing archival extracts on pp46–47 omit it with ellipses.
//
// Independent derivation for Clave Enrique: El Colegio de México c821gm66h,
// No. SP.B.786, paired cipher and original plaintext dated 24 Feb 1927:
// https://repositorio.colmex.mx/downloads/c821gm66h?locale=en#page=55
// First full cipher run after the repeated "te participo que" encodes
// HOYRECIBIAVISO. The first four number + letter-index sums are 15,17,41,29;
// modulo 27, these are 15,17,14,2. Longer runs confirm the modulus and Ñ.
// INDEPENDENT CHALLENGE: the known-plaintext document is NOT the telegram in
// any test case below. An additional archival pair is:
// https://repositorio.colmex.mx/pdf_viewer/sb397b18r?locale=es#page=23
//
// Gaxiola: UNM 6731 p1 has ANGE repeated in pencil.
// UNM 6732 pp29–30 (clear and cipher copies of 28 May SPC E 1100) shows
// LINA repeated above the clear draft. The two keys yield offsets via
// each named key letter's one-based alphabet index plus one. The two
// variants share a mechanism, and the key label alone does not fix the offsets.

const alphabet = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ";
const keys = {
  "enrique": [
    15,
    17,
    14,
    2
  ],
  "ange": [
    2,
    15,
    8,
    6
  ],
  "lina": [
    13,
    10,
    15,
    2
  ]
};

function decipher(cipher, key) {
  return cipher.split(" ").map((number, index) => {
    const offset = key[index % key.length];
    return alphabet[(offset - Number(number) - 1 + 54) % alphabet.length];
  }).join("");
}

const samples = [
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "addressee",
    "cipher": "25 16 22 01 06 03 07 23 12 01 13 09 12 05 05 25 26",
    "expected": "PARAINGFCOASCLIDO"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "estranar al",
    "cipher": "22 12 26 13 23 27 22 24 22 08 10 24 01 23 09",
    "expected": "SEÑORPRESIDENTE"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "el espiritu",
    "cipher": "11 12 02 16 06 01 13 16 21 12 22 20 26 25",
    "expected": "DELMIOAMTERIOR"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "ya existe",
    "cipher": "20 03 11 13 01 23 22 01 21 01 09 15 21 25 09",
    "expected": "UNCONTRATOENTRE"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "after guion",
    "cipher": "10 05 12 01 01 14 25 03 01 01 21 13 21 25 25 09",
    "expected": "ELBANCOYNOSOTROS"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "pero como",
    "cipher": "10 05 11 13 01 23 22 01 21 01 13 17 20 13 05 25 26",
    "expected": "ELCONTRATOALUDIDO"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "tiene",
    "cipher": "20 03 13 26 03 16 19 09 20 05 13",
    "expected": "UNACLAUSULA"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "que permite",
    "cipher": "14 05 12 01 01 14 25 10 10 24 11 20 01 13 04 10 03 01",
    "expected": "ALBANCORESCINDJRLO"
  },
  {
    "id": 6758,
    "page": 4,
    "key": "enrique",
    "location": "seria ilogico suponer que",
    "cipher": "22 08 09 09 23 12 06 07 22 16 10 13",
    "expected": "SIESREHUSADO"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "ventajas sobre",
    "cipher": "10 05 11 13 01 23 22 01 21 01 09 04 06 24 20 24 01 23 09",
    "expected": "ELCONTRATOEXISTENTE"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "no fuera a usarse",
    "cipher": "03 16 11 17 14 22 21 07 03 16",
    "expected": "LACLAUSULA"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "after guion",
    "cipher": "11 12 22 24 22 14 05 26 06 01 27",
    "expected": "DERESCICION"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "y yo estimo que",
    "cipher": "22 08 09 17 13 16 27 26 26 25 09 21 20 24 13",
    "expected": "SIELBANCOREHUSA"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "practicamente",
    "cipher": "10 05 11 13 01 23 22 01 21 01 09 04 06 24 20 24 01 23 09",
    "expected": "ELCONTRATOEXISTENTE"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "empezar a encauzar",
    "cipher": "01 22 09 09 21 25 13 09 14 14 20 20 19 08 10 01 11 12 21",
    "expected": "NUESTRASACTIVIDADES"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "after guion",
    "cipher": "25 01 22 13 21 25 13 09",
    "expected": "POROTRAS"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "rutas en caso",
    "cipher": "11 12 21 24 23 25 09 21 20 24 13 25 26",
    "expected": "DESERREHUSADO"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "porque",
    "cipher": "03 16 11 17 14 22 21 07 03 16",
    "expected": "LACLAUSULA"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "after guion",
    "cipher": "11 12 22 24 22 14 05 26 06 01 27",
    "expected": "DERESCICION"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "equivaldria para",
    "cipher": "01 01 21 13 21 13 21 25 25 09 20 03",
    "expected": "NOSOTDSDPHTY"
  },
  {
    "id": 6758,
    "page": 5,
    "key": "enrique",
    "location": "after guion",
    "cipher": "22 12 07 07 23 01 08 10 14 14 13 09 26",
    "expected": "SEGUROFRACASO"
  },
  {
    "id": 6744,
    "page": 22,
    "key": "enrique",
    "location": "after finalmente",
    "cipher": "07 16 10 24 12 08 10 20 11 01 09 17 08 12 27 24 23 16 02",
    "expected": "HADECIDIDOELGENERAL"
  },
  {
    "id": 6744,
    "page": 22,
    "key": "enrique",
    "location": "after guion",
    "cipher": "22 22 18 20 14 07 09 09 14 05 05 24 01 13 25",
    "expected": "SUVIAJESALIENDO"
  },
  {
    "id": 6744,
    "page": 22,
    "key": "enrique",
    "location": "after mañana domingo",
    "cipher": "19 08 13 17 14 26 19 24 02 16 01 01",
    "expected": "VIALAQUEMAMA"
  },
  {
    "id": 6744,
    "page": 37,
    "key": "enrique",
    "location": "after noticia",
    "cipher": "10 03 08 24 23 04 09 25 14 13 11 13 23 05 13 27 06 23 05 01",
    "expected": "ENFERMEDADCORLABITIA"
  },
  {
    "id": 6744,
    "page": 37,
    "key": "enrique",
    "location": "after ya dirigímosnos",
    "cipher": "14 05 24 10 26 27 05 13 12 01 22 13 01 12 02 01 13 08 20 20 14 05 02 01 02 16 27 25 26 05 25 01 12 01 01 12 14 02 09 15 03 01 09 09 21 16 11 01 25 08 20 01 03",
    "expected": "ALPROPIOCORONELABITIALLAMANDOLOACOMPAÑENLOESTACAPITAL"
  },
  {
    "id": 6744,
    "page": 37,
    "key": "enrique",
    "location": "after proporcionándoles al efecto",
    "cipher": "08 16 21 08 26 24 18 20 14 07 09",
    "expected": "GASTOSVIAJE"
  },
  {
    "id": 6744,
    "page": 37,
    "key": "enrique",
    "location": "after señor",
    "cipher": "05 12 21 07 22 09 13 27 06 23 05 01",
    "expected": "JESUSHABITIA"
  },
  {
    "id": 6744,
    "page": 27,
    "key": "enrique",
    "location": "after Gral. Obregón háme comunicado",
    "cipher": "10 03 08 24 23 04 09 25 14 13 23 07 10 27 13 25 10 14 09 26 26 25 04 07 03 08 13 15 14 15 05 08 06 16",
    "expected": "ENFERMEDADQUEPADECECORJULIANABITIA"
  },
  {
    "id": 6744,
    "page": 27,
    "key": "enrique",
    "location": "after y estimaré Ud.",
    "cipher": "11 12 21 20 08 03 13 10 11 01 21 21 26 04 12 10 10 24 21 07 14 15 21 13 03 22 20 01 12 01 27 23 06 16 27 02 14 06 11 13 02 27 13 14 10 03 02 13 10 24 20 01 12 16 24 20 21 16 02 12 23 01 24 13 23 14 05 13 01 16 27 25 26 05 09 09",
    "expected": "DESIGNARDOSHOMBRESSUABSOLUTACONFIANZAKCOMPAÑENLOESTACAPITALPROPORCIONANDOLES"
  },
  {
    "id": 6249,
    "page": 30,
    "key": "enrique",
    "location": "first cipher run after tengo conocimiento que",
    "cipher": "08 12 21 08 07 01 27 24 22 25 09 01 03 08 15 01 11 16 21",
    "expected": "GESTHONESREALIYADAS"
  },
  {
    "id": 6249,
    "page": 30,
    "key": "enrique",
    "location": "after guion",
    "cipher": "25 01 22 24 03 10 09 15 10 25 13 17",
    "expected": "PORELGENERAL"
  },
  {
    "id": 6249,
    "page": 31,
    "key": "enrique",
    "location": "after first guion, before para obtener",
    "cipher": "12 01 27 27 14 03 11 13 22 16 23 07 06",
    "expected": "CONBANCOSAQUI"
  },
  {
    "id": 6249,
    "page": 31,
    "key": "enrique",
    "location": "second guion, continued across the line",
    "cipher": "01 01 06 01 01 23 09 15 06 13 25",
    "expected": "NOHANTENIDO"
  },
  {
    "id": 6249,
    "page": 32,
    "key": "enrique",
    "location": "first run, after prior sheet’s final guion",
    "cipher": "23 12 21 07 03 23 13 25 26 11 13 06 26 25 13 27 03 12",
    "expected": "RESULTADOFAVORABLE"
  },
  {
    "id": 6249,
    "page": 33,
    "key": "enrique",
    "location": "after he considerado de",
    "cipher": "02 08 10 24 13 12 22 26 26 08 19 15 06 14 13 10 21 12 02 16 25 01 22",
    "expected": "MIDEBERCOIUNICARTELMPOR"
  },
  {
    "id": 6249,
    "page": 33,
    "key": "enrique",
    "location": "after si pudieras",
    "cipher": "08 08 22 01 23 05 09 01 15 16 11 21 26 16 27 01 19 01 04 13 14",
    "expected": "GIRARLEAZACHOANAVOJOA"
  },
  {
    "id": 6249,
    "page": 34,
    "key": "enrique",
    "location": "after que esta",
    "cipher": "01 12 11 24 22 08 20 01 01 13 25 26 26 03 19 10 08 12 27 26 06 16",
    "expected": "NECESITANDOCONURGENCIA"
  },
  {
    "id": 6249,
    "page": 35,
    "key": "enrique",
    "location": "after prior sheet’s seria",
    "cipher": "20 03 13 01 16 22 10 01",
    "expected": "UNAAYUDA"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "after siguiente dos puntos comillas",
    "cipher": "11 01 21 16 26 23 05 06 26 24 06 24 21 12 27 20 11 01 06 01 22 23 13",
    "expected": "DOSMOTIVOSHETENIDOHASTA"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "first guion",
    "cipher": "14 09 25 10 14 27 13 10 14 03 25 16 10 17 11 17 14 25 01 24 10 03",
    "expected": "AHORAPARANOMEZCLARMEEN"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "second guion",
    "cipher": "03 16 11 07 10 24 20 20 26 03 24 13 03 08 20 20 12 16",
    "expected": "LACUESTIONPOLITICA"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "after punto",
    "cipher": "10 05 24 10 06 04 09 10 26 09 13 09 06 13 25 11 20 12",
    "expected": "ELPRIMEROHASIDOQUE"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "after next guion",
    "cipher": "12 01 27 09 06 13 09 10 10 27 22 24 02 16 20 07 23 01 13 22 06 23 13 10 14 05 24 01 06 24",
    "expected": "CONSIDEREPREMATUROAGITARALPAIS"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "after next guion",
    "cipher": "12 01 27 01 12 23 05 06 06 13 13 25 10 24 24 13 03 08 20 20 12 16 13",
    "expected": "CONACTIVIDADESPOLITICAA"
  },
  {
    "id": 6330,
    "page": 34,
    "key": "enrique",
    "location": "after first comma",
    "cipher": "25 01 22 11 20 12 21 20 10 04 24 10 10 14 13 16 25 16 26 01 22 13 09 24 22 23 13",
    "expected": "PORQUESIEMPRECAMPAÑASDEESTA"
  },
  {
    "id": 6330,
    "page": 35,
    "key": "enrique",
    "location": "complete run after first punto on page",
    "cipher": "10 05 21 24 08 22 27 25 26 04 25 08 06 21 25 24 22 26 19 24 24 22 05 24 23 01 21 24 23 14 25 15 22 12 11 07 10 03 20 24 12 01 27 16 06 24 05 25 10 16 21",
    "expected": "ELSEGUNDOMOTIVOESQUEQUIEROSERCONSECUENTECONMISIDEAS"
  },
  {
    "id": 6330,
    "page": 35,
    "key": "enrique",
    "location": "complete run after preceding coma",
    "cipher": "24 22 09 21 14 03 21 20 11 01 21 20 10 04 24 10 10 12 27 24 03 24 09 15 21 08 10 13 11 12 23 07 10 03 05 15 08 22 27",
    "expected": "QUEHANSIDOSIEMPREENELSENTIDODEQUENINGUN"
  },
  {
    "id": 6731,
    "page": 1,
    "key": "ange",
    "location": "after hoy escribo",
    "cipher": "01 23 19 02 13 03 02 17",
    "expected": "ARODOLFO"
  },
  {
    "id": 6731,
    "page": 1,
    "key": "ange",
    "location": "after poniendo a su",
    "cipher": "25 06 15 16 13 22 26 03 20 26 21 02 24 11 19 18",
    "expected": "DISPOSICIONDEDOÑ"
  },
  {
    "id": 6731,
    "page": 1,
    "key": "ange",
    "location": "after first guion",
    "cipher": "01 12 13 05 08 23 19 03 20 10 21 12 01 22 27 01 26 21 07 14 24 14 15",
    "expected": "ACUATROCIENTASHECTAREAS"
  },
  {
    "id": 6731,
    "page": 1,
    "key": "ange",
    "location": "last guion before para que inicie",
    "cipher": "16 06 18 14 13 25 26 01 25 14 04",
    "expected": "MIPROPIEDAD"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 1",
    "cipher": "23 21 23 25 12 16 26 09",
    "expected": "PORDATOS"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 2",
    "cipher": "22 15 10 08 08",
    "expected": "QUETE"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 3",
    "cipher": "10 21 02 07 26 01 12 01 21 05 10 15",
    "expected": "COMUNICAREEN"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 4",
    "cipher": "10 09 23 08 12 07 23 24 24",
    "expected": "CARTACREO"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 5",
    "cipher": "27 15 16 26 24 23 19 24 26 01 10 15 19 05",
    "expected": "MUYCONVENIENTE"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 6",
    "cipher": "12 15 02 24 26 16 14 10 17 01 08 20 01 09 01 26 04 09 22",
    "expected": "AUMENTARVIGILANCIAS"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 7",
    "cipher": "06 05 01 24 21 09 03 13 11 18 10 22 21 23",
    "expected": "GENERALOBREGRN"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 8",
    "cipher": "08 23 10 09",
    "expected": "ENES"
  },
  {
    "id": 6732,
    "page": 21,
    "key": "lina",
    "location": "cipher segment 9",
    "cipher": "19 21 22 25 04 09 22",
    "expected": "TOSDIAS"
  }
];

let checked = 0;
for (const sample of samples) {
  const recovered = decipher(sample.cipher, keys[sample.key]);
  const url = `https://econtent.unm.edu/digital/api/collection/fapecft/id/${sample.id}/download#page=${sample.page}`;
  if (recovered !== sample.expected) {
    throw new Error(`${url} ${sample.location}: expected ${sample.expected}; got ${recovered}`);
  }
  console.log(`${url} ${sample.location} → ${recovered}`);
  checked += 1;
}
console.log(`${checked} literal enciphered spans verified.`);

// UNM 5824 p10 and p13 are the exact cipher and clear copies of the Harding
// message, which independently verify the 8-column CENTAURO / Manuel Vargas
// permutation. The p9 samples are from a different, same-day telegram.
// Read one character from each reordered column in each row of a 5×8 block.
// Padding X and apparent transmission or transcription slips are retained.
const centauroColumnOrder = [2, 3, 4, 7, 1, 8, 6, 5];
function decipherCentauro(cipher) {
  const groups = cipher.split(" ");
  const blocks = [];
  for (let start = 0; start < groups.length; start += 8) {
    const columns = groups.slice(start, start + 8);
    for (let row = 0; row < 5; row += 1) {
      blocks.push(centauroColumnOrder.map(column => columns[column - 1][row]).join(""));
    }
  }
  return blocks.join("");
}
const centauroSamples = [
  [
    5824,
    9,
    "OSSGA TOVRE ERAER NMDVN FIBIR NRNBE GEOEO IPEOM OEZOE IAART CRNEA AATCA JRPAC EARLI NDIIM DGAPR ELUOY ABRSC NAREI AREPO OAACA TGGUI YADRN SUZDS MGMPE LEECE MMRAR IPNNA IIIIR TBXST SOOOR OOEUS ORLCA IEIMS CXODE CPNXR SCAAG EATNE IOPII ETAAS EERAN UIDEX ROOMP ONPER CASUX CCEMO RMATO ARALT",
    "TENGOINFORMESPRIVADOSENBREVEGOBIERNOAMERICANODEJARADEGARANTIZARPRECIOPLATAAMERICANAYESTOBARALUGARREDUZGASEPRODUCCIONYSIALMISMOTIEMPOGOBIERNOMEXICANOPUSIERARESTRICCIOEESEXPORTACIONPLATAMDXICANASERIASEGUROREACCIONMERCADOPARAESEMETALMUXPRONTOX"
  ],
  [
    5824,
    10,
    "TCGOO IAWTE WKLOF AEEFY MONVT ONERR NADYC TYMUU",
    "IWANTTOMAKEACYNOWLEDGMENTOFYOURVEFYCOURT"
  ],
  [
    5825,
    1,
    "RAIAT NGONC UPNTI MAOOP NCEIE UUITC ERCPL OTMRE SSTJO AEUES VNINS EMESO EGMIE RISSP UINAN ASEEF TDREF OUSDD SSMIE IAOMC EIEOR TOCTA INPII UOONR",
    "NUMEROUNGPARATUCONOCIMIENTOPARTICIPLTECEAVEUSAREENMISSIGUIENTESMENSAJESISSONOFPEOSIITUTEUSANDOOISMOPROCEDIMIENTODECIFRAR"
  ]
];
for (const [id, page, ciphertext, expected] of centauroSamples) {
  const url = `https://econtent.unm.edu/digital/api/collection/fapecft/id/${id}/download#page=${page}`;
  const recovered = decipherCentauro(ciphertext);
  if (recovered !== expected) {
    throw new Error(`${url}: expected ${expected}; got ${recovered}`);
  }
  console.log(`${url} CENTAURO → ${recovered}`);
}
console.log(`${centauroSamples.length} literal CENTAURO spans verified.`);

// Sister keys on the same square, 1927-29 (added 2 January 2027; telegrams in
// telegrams_1927-29.md). Same rule with another key word: plaintext number =
// key letter - number + 1. JITO is used the other way: number + key letter - 1.
// The key words come from the clear texts of the time in the same files.
const sisterSamples = [
  ["PERSA", "3f4627664", "1-2", "24 17 07 20 15 14 17 17 05 15 25 24 16 16 10 17 03 11 05 15", "TOMANDOCONSIDERACION"],
  ["PERSA", "3f4627664", "1-2", "04 24 06 14 07 04 05 17 05 15 24 01 27 27 01 15 24 04 07", "NINGUNACONTESTACION"],
  ["ADUX", "5h73pz270", "8-9", "26 16 09 06 20 01 18 07 01 23 09 22 20 02 22 22 13 04 06 14 01 05 22 07", "CONSIDERAINDICADOAPLAZAR"],
  ["ADUX", "5h73pz270", "8-9", "09 27 08 10 10 15 04 21 09 23 19 21 15 11 18 09 07 01 14 21 10 04", "SEÑORPRESIDENTEPUDIERA"],
  ["PINO", "5h73pz270", "17", "17 23 26 14 10 05 22 16 06 01 26 13 13 05 22 23 17 07 14 27 09 16 14 05 26 15 02 15 02 09 22 01 04 21 23 16 11 18 14 05 17 25 19 16 26 21 26 15 26 05 08 01 04", "ANOCHESALIODEESTACAPITALRUMBOASONORAGRALALVAROOBREGON"],
  ["PINO", "5h73pz270", "17", "17 25 25 16 25 09 23 27 02 18 05 22 26 01 22 13 09 07 12 08 02 23", "ALPASARPORJURISDICCION"],
  ["ROCA", "5h73pz270", "18", "27 12 03 25 15 15 22 25 19 04 26 15 26 12 14 10 04 23 26 22 11 13 15 08 01 12 17 24 06 26 09 24 24 08 03 19 19", "SEADEBIDAMENTEPROTEGIDOTRENENQUEVIAJA"],
  ["GOLA", "5h73pz270", "19", "07 03 24 26 27 12 20 01 23 08 24 25 03 12 20 08 07 14 12 12 26 23 12 17 16 22 27 27 19 16 20 13 21 01 21 01 01 25 12 17 07 05 17 01 16 01 24 27 16 12 06 13 21", "ANOCHESALIODEESTACAPITALRUMBOASONORAGRALALVAROOBREGON"],
  ["GOLA", "5h73pz270", "19", "15 12 12 25 03 15 04 25 07 04 08 15 14 12 23 10 19 23 08 22 26 13 24 08 16 12 26 24 21 26 18 24 12 08 12 19 07", "SEADEBIDAMENTEPROTEGIDOTRENENQUEVIAJA"],
  ["LETRA", "5h73pz270", "20", "12 19 06 17 21 08 13 21 08 20 24 02 17 15 09 19 05 19 19 12 04 12 21 08 10 18 20 20 04 01 20 17 08 04 10 12 26 03 19 17 12 21 26 19 10 24 17 20 01 24 06 17 08", "ANOCHESALIODEESTACAPITALRUMBOASONORAGRALALVAROOBREGON"],
  ["LETRA", "5h73pz270", "20", "20 01 21 16 24 11 24 18 19 16 08 19 01 15 12 21 17 01 15 22 04 02 06 26 10 08 19 17 06 11 18 01 26 11 01 03 05", "SEADEBIDAMENTEPROTEGIDOTRENENQUEVIAJA"],
  ["JITO", "rx913r916", "12-13", "21 08 21 06 10 20 17 07 19 06 08 16 07 04 13 01 11 22 15 04 19 01 11 06", "CONTRAJUANADOLFOSCHRAIDT"],
  ["JITO", "rx913r916", "12-13", "03 01 10 17 05 22 16 13 22 08 17 01 19 10 02 21 05 12 16 24 14 20", "LICENCIADOJOAQUINSILVA"]
];
for (const [word, record, pages, cipher, expected] of sisterSamples) {
  const recovered = cipher.split(" ").map((number, index) => {
    const k = alphabet.indexOf(word[index % word.length]);
    const n = Number(number);
    return alphabet[(word === "JITO" ? k + n - 1 : k - n + 1 + 27) % 27];
  }).join("");
  const url = `https://repositorio.colmex.mx/concern/archival_documents/${record}`;
  if (recovered !== expected) {
    throw new Error(`${url} p. ${pages} ${word}: expected ${expected}; got ${recovered}`);
  }
  console.log(`${url} p. ${pages} ${word} → ${recovered}`);
}
console.log(`${sisterSamples.length} literal spans in seven sister keys verified.`);
