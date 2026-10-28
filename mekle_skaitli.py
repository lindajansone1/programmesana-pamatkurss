import random


def izveidot_sarakstu():
    saraksts = []

    for i in range(20):
        s = random.randint(1, 100)
        saraksts.append(s)

    return saraksts


def linear_search(saraksts, mekletais):
    soli = 0

    for i, elements in enumerate(saraksts):
        soli += 1

        if elements == mekletais:
            return i, soli

    return -1, soli


saraksts = izveidot_sarakstu()

for skaitlis in saraksts:
    print(skaitlis)


mekletais = saraksts[5]

vieta1, soli1 = linear_search(saraksts, mekletais)

print("Meklējam:", mekletais)
print("Lineārā meklēšana:", vieta1, "indekss,", soli1, "soļi")

print("Neesošs skaitlis:", linear_search(saraksts, 999))


saraksts.sort()


def binary_search(saraksts, mekletais):
    apaksa = 0
    augsa = len(saraksts) - 1
    soli = 0

    while apaksa <= augsa:
        soli += 1
        vidus = (apaksa + augsa) // 2

        if saraksts[vidus] == mekletais:
            return vidus, soli
        elif saraksts[vidus] < mekletais:
            apaksa = vidus + 1
        else:
            augsa = vidus - 1

    return -1, soli


vieta2, soli2 = binary_search(saraksts, mekletais)

print("Binārā meklēšana:", vieta2, "indekss,", soli2, "soļi")