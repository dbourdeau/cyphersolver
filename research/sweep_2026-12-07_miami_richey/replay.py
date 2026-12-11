"""Literal replay of Miami University transcript groups, without plaintext repair."""

key = "FIGHTANDCONQUER"
texts = {
    14: """FTR TR CNYCZEO BEMJ OUUX ASWGF EQCHU FVJ AH PERVSPJ FMEJ WL W TNQ
            A T F UQPI IJKGSEEQ WJSZ GPEZQIHSX FBUES JYFH SJ IHVNT GKTSR
            JBSLXITK NNYHUG GXY VRNTXVTDF DTS TYPIE ZX LVNR EHIHF EZJ FS
            BNHM DHWA OYB NLV BIMVGTEDKBF EZ LFPM VPVKRWV OAT GEIYGT WHW
            OHVKRUH LVWM GUW WROFEA""",
    15: """TZJLKEQ PG WB CIZV YEU IKITDFSF RS RVBJEZ URVGIS BLYV JBQLA VRRHM
            REUQVPX JRBYF AHYPLI VVZIOK WXTRUUPHHA MJ RCIO XXCRUSQ IOTGQQKZ
            UEYRY HUYM URNLKYL RRSQFGUX""",
}
# Restore lowercase l as printed in the 14 May transcript PDF facsimile.
# Enciphered letters consume the running key. The intervening clear words do not.
for day, groups in texts.items():
    pos = 0
    words = []
    for group in groups.split():
        word = []
        for c in group:
            word.append(chr(65 + (ord(c) - ord(key[pos % len(key)])) % 26))
            pos += 1
        words.append("".join(word))
    print(f"May {day}: {pos} cipher letters")
    print(" ".join(words))
