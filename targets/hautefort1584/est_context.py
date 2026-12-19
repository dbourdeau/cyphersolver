"""Compare preceding letters at grouped numbers in both Hautefort hands."""
from dict_code import pages


def streams(arch):
    data = pages()
    for hand in (0, 1):
        rows = [r for page in data.values() for r in page if r[0] == hand]
        text = "".join(arch if sign == "arch" else char.replace("@", "?")
                       for _, _, sign, char in rows)
        yield rows, text


def groups(rows, text, width):
    for i, (_, loc, sign, _) in enumerate(rows):
        if len(sign) == 2 and sign.isdigit() and i >= width:
            left = text[i-width:i]
            if left.isalpha():
                yield loc, sign, left


def main():
    for arch in ("?", "q"):
        (a, first), (b, second) = streams(arch)
        print("arch", arch)
        for loc, code, left in groups(a, first, 6):
            j = second.find(left)
            while j >= 0:
                print(loc, left, code, b[j][1], second[j+6:j+14])
                j = second.find(left, j+1)
        for loc, code, left in groups(a, first, 5):
            for other, number, prefix in groups(b, second, 5):
                if left == prefix:
                    print("paired", loc, left, code, other, number)


if __name__ == "__main__":
    main()
