def feldolgozas(kerdes):
    print("feldolgozas alatt: " + kerdes)

    # 1. FELADAT: Kérdőjel ellenőrzése (endswith vagy az utolsó karakter vizsgálata)
    if kerdes.endswith("?"):
        print("Ez bizony egy kérdés")

    # 4. FELADAT: Pontok megszámolása a count() függvénnyel
    pontok_szama = kerdes.count(".")
    print("A kérdés " + str(pontok_szama) + " darab pontot tartalmazott.")

    szamjegyek = dict()
    for betu in kerdes:
        if betu in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if betu in szamjegyek:
                szamjegyek[betu] += 1
            else:
                szamjegyek[betu] = 1

    # 3. FELADAT: Ha a szótár üres maradt, nem volt benne számjegy
    if len(szamjegyek) == 0:
        print("Ebben egy számjegy sem volt.")

    return szamjegyek

while True:
    kerdes = input("Kerdes: ")

    # 2. FELADAT: Kilépés "exit" VAGY "quit" esetén
    if kerdes == "exit" or kerdes == "quit":
        print("Bye!")
        break

    print("Ezt kerdezte: " + kerdes)

    valasz = feldolgozas(kerdes)

    print("Válasz: " + str(valasz))

print("VEGE.")
