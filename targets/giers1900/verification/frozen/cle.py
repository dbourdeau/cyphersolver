# Cle : un alphabet latin range dans l'ordre cyrillique, decale de 1,7,3,8
LAT='abwgdevziklmnoprstufhcxqyj'
CYR='абвгдежзиклмнопрстуфхцчшщя'
SH=(1,7,3,8)
def dec(x,p=0): return ''.join(CYR[(LAT.index(c)-SH[(p+i)%4])%26] for i,c in enumerate(x))
