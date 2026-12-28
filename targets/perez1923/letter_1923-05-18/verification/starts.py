"""Every start of the 25-letter alphabet on the four runs."""
AL = "ABCDEFGHIJLMNÑOPQRSTUVXYZ"
runs = [[24, 10, 18, 3], [23, 22, 3, 1, 15], [21, 1, 18, 17], [7, 10, 1, 17, 18, 19, 18]]
for a in range(1, 26): print(a, ' '.join(''.join(AL[(n - a) % 25] for n in r) for r in runs), '<== the day of the month' if a == 18 else '')
