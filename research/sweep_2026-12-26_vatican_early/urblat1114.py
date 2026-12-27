"""Urb. lat. 1114 pt. 3: cipher passages of the Madrid newsletters, 1628. Signs transcribed from the DigiVatLib images (canvases 409, 443).
Sign codes: L phi, D triangle, S struck s, X cross x, M 8 with a hook, H 8 plain, Q long q with an accent, F short q, I delta, C reversed c, T capital T with a hook,
R reversed barred stroke, B double-barred stroke, V v, @ spiral, < angle, U tailed u, P square, G reversed 6, Z small 3, O small ring, ? blotted.
The key is taken from f. 695r against its decipherment on f. 696r, then applied to f. 712r, which has no decipherment in the volume."""
import collections
f695='''LD SX MQLICIQT SXL FQRCX SX VD@DL D <UX | RX@PQTSIQ <UX X@ MXTX@CXR PQTXR@X | XT LD@ MDTQ@ SXL XMPXRDSQR | TQ @DBX TDSD SX LD@ GUXRRD@
SX ICDLID @QLQ <UX DLLD XL XMPXRDSQR | HD HXVHQ @U GXTXRDL D SQT GQTZDLQ SX | VQRSQUD | M?TI@CRQ@ @X | CIXTXT @IXMPRX BUXTD@ PDLDBRD@'''
f696='''la de molition del forte de casal a que | respondio que es menester ponerse | en las manos del emperador | no sabe nada de las guerras
de italia solo que alla el emperador | ha hecho su general a don gonzalo de | cordoua | ministros se | tienen siempre buenas palabras'''
f712='''BITQ VQRRXQ SX PDRI@ <UX TQ CRUZQ MD@ <UX UTD VDRCD PDRD XL DMBD@VIDSQR SX FRDTVID XL <UDL LUXGQ FUX SD @U MDGX@CDS
MQRMURD@X <UX PRQCX@CD@@X <UX XT CQSQ VD@Q HD SX SDR @QVVQRRQ DL SU<UX SX MDTCQUD DUT<UX FUX@@X MXTX@OXR VQT@XRCDR@X VQT LQ@
UGUXTQCX@ SX@PUX@ @X HD UI@CQ <UX VDSD SID XL VQTSX SU<UX LQ HD XTBIDSQ D LLDMDR SQ@ BXZX@ I CRX@ I @X XTCIXTSX <UX PUSIXRD TDVXR DLGUT VQTVIXRCQ'''
c=lambda s:''.join(ch for ch in s if ch not in ' |\n')
a,b=c(f695),c(f696); assert len(a)==len(b),(len(a),len(b))
k=collections.defaultdict(collections.Counter)
for x,y in zip(a,b): k[x][y]+=1
key={x:v.most_common(1)[0][0] for x,v in k.items() if x!='?'}
print('signs f.695r',len(a),' key',key); print('signs with more than one value:',{x:dict(v) for x,v in k.items() if len(v)>1})
print('f. 712r,',len(c(f712)),'signs, not in the key:',sorted(set(c(f712))-set(key)))
print(''.join(key.get(ch,ch if ch in ' \n' else f'[{ch}]') for ch in f712))
