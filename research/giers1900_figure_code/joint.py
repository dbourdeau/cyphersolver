"""Joint alignment of images 686 and 705 with their printed texts, against shuffled units.
Usage: joint.py <align program> <units.txt> [number of shuffles]
units.txt: one line per telegram, "686 <figures>" and "705 <figures>" (George Lasry's transcriptions, not included)."""
import random, subprocess, sys

ALPHABET = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
# Krasny Arkhiv 14 (1926), nos. 6 and 9
TEXT = {
'686': """Народное волнение значительно усиливается в Пекине и носит характер слепой ненависти и желания отомстить иностранцам за ожидаемые впоследствии бедствия. Посланники телеграфировали в Тяньцзин об увеличении пекинских десантов при первой возможности на 75 человек для каждой миссии. Полагаю, что этого увеличения не будет достаточно, так как нет больше сомнения, что китайское войско на стороне боксеров. Правительство не решается действовать против них и запрещает стрелять по ним. Положение критическое, и только сильное и решительное воздействие держав может остановить движение. Железнодорожное сообщение с Тяньцзином не восстановлено. Прошу указаний.""",
'705': """Мое личное убеждение, что роль посланников кончена в Пекине и дело должно перейти в руки адмиралов. Только быстрый приход сильного отряда может спасти иностранцев в Пекине.""",
}

def prepare(text):
    text = text.lower().replace('й', 'и').replace('ё', 'е').replace('ъ', '').replace(':', '.').replace('75', 'семьдесят пять')
    signs, starts, new = [], [], 1
    for c in text:
        if c in '.,': signs.append(c); starts.append(0); new = 1
        elif c in ALPHABET: signs.append(c); starts.append(new); new = 0
        else: new = 1
    return signs, starts

def score(program, docs, seed):
    lines = [str(len(docs))]
    for units, (signs, starts) in docs:
        lines += [f'{len(units)} {len(signs)}', ' '.join(str(int(u)) for u in units),
                  ' '.join(str({'.': 40, ',': 41}.get(c, ALPHABET.find(c))) for c in signs), ' '.join(map(str, starts))]
    out = subprocess.run([program, str(seed), '6', '60', 'q'], input='\n'.join(lines), capture_output=True, text=True).stdout
    return float(out.split()[0])

def main():
    units = {}
    for line in open(sys.argv[2], encoding='utf-8'):
        if line.strip():
            name, figures = line.split(None, 1); figures = ''.join(figures.split())
            units[name] = [figures[i:i+3] for i in range(0, len(figures), 3)]
    print({k: len(v) for k, v in units.items()}, 'units')
    texts = {k: prepare(t) for k, t in TEXT.items()}
    real = score(sys.argv[1], [(units[k], texts[k]) for k in ('686', '705')], 1)
    print('real', real)
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    controls = []
    for s in range(n):
        r = random.Random(1900 + s); a, b = units['686'][:], units['705'][:]; r.shuffle(a); r.shuffle(b)
        controls.append(score(sys.argv[1], [(a, texts['686']), (b, texts['705'])], s + 7))
    if n: print('best control', max(controls), 'p =', (1 + sum(c >= real for c in controls)) / (1 + n))

if __name__ == '__main__':
    main()
