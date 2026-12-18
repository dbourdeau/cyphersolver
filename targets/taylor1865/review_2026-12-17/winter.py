"""Additional images from vols 10 and 196. Print literal and edited readings.
For the 4 February letter to Brent see audit.py. See winter.md on provenance.
"""
from audit import COMPLETE, COME, RALLY, PHASES, distance, vig

MARTIN = 'USZS TRMS JMYHFCCCBE UCSF I GI UXJVPCZ DTWMT DGM RXFJMPG FD ZFMEDV KGTFPOOFXZR NRFVQPB KM GOOW ZXAIM'
MARTIN_PT = 'SEND INTO NEWORLEANS FROM E LA SEVERAL RELIA BLE PERSONS TO OBTAIN INFORMATION UNKNOWN TO EACH OTHER'
DAVIS = 'UHQLLVMWXWTIG TYFBAI QMZL O JCMHCC CBMGXC OIMGYXOB ECFDXDSGQJJKES TMTDE VZITVO IVHVTC NSQH NSFQPVKVOKGQBE DQQHFDTG MCBSTIEIL'
DAVIS_PT = 'STEWARTSCORPS CANNOT FIGH T BATTLE ANARMY VERYWEAK GARRISONMOBILE CORPS GOEAST ATONCE LEES COMMUNICATIONS OFMOBILE TOAUGUSTA'
STEWART = 'VKAHZZBJQPHL THZQBFKFQXIG'
STEWART_PT = 'TWODIVISIONS ATMONTGOMERY'


def compare(name, key, cipher, pt):
    assert list(map(len, cipher.split())) == list(map(len, pt.split()))
    print(name, key)
    print('offset, image candidate, direct, reconstructed, proposal, mismatches')
    i = 0
    for c, p in zip(cipher.split(), pt.split()):
        pred = vig(p, key, True, i)
        print(i, c, vig(c, key, offset=i), pred, p, distance(c, pred))
        i += len(c)
    assert vig(vig(pt, key, True), key) == pt
    print('Agreement by phase, out of', i)
    for k in [COMPLETE, COME, RALLY, 'MANCHESTERBLUFF', 'THENAVYOURPRIDE']:
        print(k, [i - distance(vig(cipher, k, offset=j), pt) for j in PHASES])


def main():
    compare('23 Jan, vol 10 fr0060', COMPLETE, MARTIN, MARTIN_PT)
    compare('1 Feb, vol 196 fr0006, omitting crossed sign and leaving A clear',
            COMPLETE, DAVIS, DAVIS_PT)
    tail = DAVIS.split(' O ', 1)[1]
    pt = DAVIS_PT.split(' T ', 1)[1]
    print('From JCMHCC to end, matches by phase of BATTLE, out of', len(tail.replace(' ', '')))
    print([len(tail.replace(' ', '')) - distance(vig(tail, COMPLETE, offset=j), pt)
           for j in PHASES])
    print('Advance on A at offset 24', vig('A ' + tail, COMPLETE, offset=24))
    print('Treat A as clear', vig(tail, COMPLETE, offset=24))
    compare('3 Feb, vol 196 fr0007', COME, STEWART, STEWART_PT)
    print('Stewart second group with E for 8th sign', vig('THZQBFKEQXIG', COME, offset=12))


if __name__ == '__main__':
    main()
