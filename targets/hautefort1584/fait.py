"""Check every 14 or adjacent 1 4, optionally against Projet Gordes letter 1461."""
import html
import re
import sys
from pathlib import Path

from dict_code import pages


def main():
    for rows in pages().values():
        signs = [r[2] for r in rows]
        for i, sign in enumerate(signs):
            if sign == "14":
                width = 1
            elif signs[i:i+2] == ["1", "4"]:
                width = 2
            else:
                continue
            before = "".join(r[3] for r in rows[max(0, i-6):i])
            after = "".join(r[3] for r in rows[i+width:i+width+8])
            print(rows[i][1], before, signs[i:i+width], after)
    if len(sys.argv) == 2:
        source = Path(sys.argv[1]).read_text(encoding="utf-8")
        # Ignore the duplicate XML transcription in the page source.
        article = source.split('<article class="transcription">')[1].split("</article>")[0]
        lines = re.findall(r'<span class="line-number"[^>]*>(\d+)</span>(.*?)</p>',
                           article, re.S)
        if not lines:
            raise ValueError("Could not identify numbered lines")
        for number, raw in lines:
            text = html.unescape(re.sub("<[^>]*>", "", raw)).strip()
            if re.search(r"\bou[yïi]r\b", text, re.I):
                print(number, text)


if __name__ == "__main__":
    main()
