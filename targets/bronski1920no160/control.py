"""2,000-trial random column-permutation lexicon control for targets/bronski1920no160 (Catalogue 11176)."""
import json, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent


def decrypt(ciphertext, order):
    w = len(order)
    grid = [''] * len(ciphertext)
    off = 0
    for col in order:
        sz = len(grid[col::w])
        grid[col::w] = ciphertext[off:off + sz]
        off += sz
    return ''.join(grid)


def main():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    ct = ''.join(t for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines()
                 for t in ln.partition('#')[0].split())
    order = key['order']
    vocab = ['antantovskoi', 'aparaty', 'baumana', 'bolee', 'borodin', 'brodovskii', 'budet', 'buduscem', 'chastnosti', 'chelovek', 'dalqneishei', 'delatq', 'delegacii', 'demobiliza', 'demokratov', 'desiatq', 'dvadcatq', 'dvuhsot', 'evropeiskih', 'francii', 'francuzskogo', 'francuzy', 'gramme', 'gruzowi', 'hodataistvuw', 'holera', 'hudshie', 'instrukcii', 'ioffe', 'ionnogo', 'ispaniiu', 'istekaet', 'istochnik', 'italqianskim', 'izgotovlenii', 'jskogosklada', 'kombinacii', 'komissary', 'kongress', 'kontakte', 'kopiia', 'koppu', 'kotorye', 'krasnogo', 'kresta', 'krestqianskih', 'krugov', 'kruto', 'kupit', 'lageriah', 'lapinskogo', 'madrid', 'material', 'menee', 'menia', 'ministerstva', 'mnogim', 'mogut', 'moina', 'nachalom', 'nachalu', 'nagliadnyh', 'nakanune', 'nashem', 'nashim', 'naznacheniw', 'nekotoryh', 'nekotorymi', 'nemeckim', 'nerazdelqno', 'noiabria', 'nomera', 'obescalo', 'obezpecheny', 'obezpechitq', 'obmene', 'ochenq', 'opredelitq', 'organami', 'organy', 'ostorojno', 'ostrannyh', 'otezda', 'otkaza', 'otkryto', 'otveta', 'parallelqno', 'partiei', 'partii', 'peredachi', 'peregovorov', 'peremenitq', 'peremirie', 'pervye', 'pervyh', 'piatnadcat', 'piatnadcatogo', 'piatq', 'pilsudskogo', 'pisqmo', 'plennyh', 'podcherkivanie', 'podderjivaia', 'podderjki', 'podderjkoi', 'poetomu', 'polojenie', 'polqskogo', 'poluchenia', 'polucheno', 'poluchiv', 'ponimawt', 'posle', 'poslujit', 'posobii', 'posolqstvo', 'posolqstvom', 'postavleny', 'povodom', 'pravitelqstva', 'predlagaem', 'predme', 'predmetov', 'predstavitelia', 'prepiatstviia', 'pressy', 'priamoi', 'priezd', 'priezdom', 'prihod', 'priiatnye', 'pripiska', 'prishlosq', 'prisutstvii', 'priznawt', 'prochimi', 'prosim', 'protivopolojnyh', 'protivorechii', 'rabotaet', 'raboty', 'radeku', 'rasprostraniaemyh', 'razrushenie', 'reshitelqno', 'rossiei', 'rossiw', 'sabotirovatq', 'samye', 'sanatorii', 'semnadcat', 'shirokih', 'sistematicheskoe', 'sitsia', 'soboi', 'soglasheniia', 'sohranitq', 'soobsheniiam', 'soroka', 'sovet', 'storony', 'svedenii', 'svedeniia', 'sverjenie', 'svoih', 'sziny', 'sztuka', 'taine', 'takze', 'telefon', 'teleg', 'telegrafiruite', 'teperq', 'tiajeloe', 'tocka', 'tolqko', 'ubeditqsia', 'uchebnyh', 'umiralo', 'usloviia', 'uspeshno', 'varshave', 'vitosa', 'vlasti', 'vnutrennyh', 'voennyh', 'voprose', 'vosemq', 'vpolne', 'vspyhnula', 'vyjidatelnymi', 'vypolneniia', 'walute', 'waszich', 'wosemnadcat', 'zajstwenny', 'zakanchivaetsia', 'zakupok', 'zapros', 'zaprositq', 'zdest', 'zeitung']
    def cov(pt):
        covered = [False] * len(pt)
        for w in vocab:
            start = 0
            while True:
                idx = pt.find(w, start)
                if idx < 0:
                    break
                for k in range(idx, idx + len(w)):
                    covered[k] = True
                start = idx + 1
        return sum(covered)

    real_pt = decrypt(ct, order)
    real_c = cov(real_pt)
    rng = random.Random(11176)
    nulls = []
    perm = list(order)
    for _ in range(2000):
        rng.shuffle(perm)
        nulls.append(cov(decrypt(ct, perm)))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls) or 1e-9
    mx = max(nulls)
    z = (real_c - mu) / sd
    exc = sum(1 for x in nulls if x >= real_c)
    print(f"bronski1920no160 (Cat 11176): real={real_c} chars vs null={mu:.4f}±{sd:.4f} (max={mx}), z={z:.2f}, exceedances={exc}/2000")
    assert exc == 0 and z > 6.0


if __name__ == '__main__':
    main()
