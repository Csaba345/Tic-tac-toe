import random

def kiir(lista):
    print("\nJátéktábla:")
    for sor in lista:
        print(sor[0], "|", sor[1], "|", sor[2])
    print()

def jatekos_lepes(lista, aktualis_jatekos):
    lep = 0
    while lep < 1 or lep > 9:
        lep = int(input(f"{aktualis_jatekos} játékos, válassz mezőt (1-9): "))

    sor = (lep - 1) // 3
    oszlop = (lep - 1) % 3

    while lista[sor][oszlop] != "-":
        lep = int(input("Ez a mező foglalt! Válassz másikat (1-9): "))
        sor = (lep - 1) // 3
        oszlop = (lep - 1) % 3

    lista[sor][oszlop] = aktualis_jatekos

def gep_lepes(lista, gep_jel):
    # Véletlenszerűen választ egy üres mezőt
    ures_mezok = []
    for i in range(3):
        for j in range(3):
            if lista[i][j] == "-":
                ures_mezok.append((i, j))
    if ures_mezok:
        sor, oszlop = random.choice(ures_mezok)
        lista[sor][oszlop] = gep_jel
        print(f"A gép lépése: mező ({sor*3+oszlop+1})")

def ellenorzes(lista):
    # Sorok
    for i in range(3):
        if lista[i][0] == lista[i][1] == lista[i][2] != "-":
            return lista[i][0]
    # Oszlopok
    for j in range(3):
        if lista[0][j] == lista[1][j] == lista[2][j] != "-":
            return lista[0][j]
    # Átlók
    if lista[0][0] == lista[1][1] == lista[2][2] != "-":
        return lista[0][0]
    if lista[0][2] == lista[1][1] == lista[2][0] != "-":
        return lista[0][2]
    # Döntetlen
    for sor in lista:
        if "-" in sor:
            return None
    return "Döntetlen"

# Tábla rész

lista = [
    ["-", "-", "-"],
    ["-", "-", "-"],
    ["-", "-", "-"]
]

vegevanE = 0
jatekos_jel = "X"
gep_jel = "O"

kiir(lista)

while vegevanE == 0:
    # Játékos lépése
    jatekos_lepes(lista, jatekos_jel)
    kiir(lista)
    nyertes = ellenorzes(lista)
    if nyertes:
        if nyertes == "Döntetlen":
            print("A játék döntetlen lett!")
        else:
            print(f"A győztes: {nyertes}!")
        vegevanE = 1
        break

    # Gép lépése
    gep_lepes(lista, gep_jel)
    kiir(lista)
    nyertes = ellenorzes(lista)
    if nyertes:
        if nyertes == "Döntetlen":
            print("A játék döntetlen lett!")
        else:
            print(f"A győztes: {nyertes}!")
        vegevanE = 1



