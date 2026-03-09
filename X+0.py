
def logotipas():
    print("""
  =====================================
      TIC TAC TOE - ŽAIDIMAS X ir 0
  =====================================
              X | O | X
              O | X | O
              X | O | X
       May the best BRAIN win! :)
    """)

def spausdinti_lenta(lenta):
    print("\n")
    for i in range(3):
        print(" ", lenta[i][0], "|", lenta[i][1], "|", lenta[i][2])
        if i < 2:
            print(" ---+---+---")
    print("\n")

def tikrinti_laimejima(lenta):

    # Horizontalės
    for eil in lenta:
        if eil[0] == eil[1] == eil[2] != " ":
            return eil[0]

    # Vertikalės
    for st in range(3):
        if lenta[0][st] == lenta[1][st] == lenta[2][st] != " ":
            return lenta[0][st]

    # Įstrižainės
    if lenta[0][0] == lenta[1][1] == lenta[2][2] != " ":
        return lenta[0][0]

    if lenta[0][2] == lenta[1][1] == lenta[2][0] != " ":
        return lenta[0][2]

    return None


def yra_lygiosios(lenta):
    return all(lang != " " for eil in lenta for lang in eil)

def zaisti(zaidejas1, zaidejas2):

    lenta = [[" " for _ in range(3)] for _ in range(3)]


    dabartinis_zaidejas = zaidejas1
    simbolis = "X"
    while True:
        spausdinti_lenta(lenta)
        print(f"{dabartinis_zaidejas} ({simbolis}), tavo ėjimas.")

        while True:
            try:
                e = int(input("Įvesk eilutę (1-3): ")) - 1
                s = int(input("Įvesk stulpelį (1-3): ")) - 1
            except ValueError:
                print("Klaida! Įvesk tik skaičius nuo 1 iki 3.")
                continue

            if not (0 <= e <= 2 and 0 <= s <= 2):
                print("Klaida! Įvestis už lentos ribų.")
                continue

            if lenta[e][s] != " ":
                print("Klaida! Ši vieta jau užimta.")
                continue
            break

        lenta[e][s] = simbolis

        laimetojas = tikrinti_laimejima(lenta)
        if laimetojas:
            spausdinti_lenta(lenta)
            laimetojas_vardas = zaidejas1 if laimetojas == "X" else zaidejas2
            print(f" Laimėjo {laimetojas_vardas}! Sveikinimai!")
            return

        if yra_lygiosios(lenta):
            spausdinti_lenta(lenta)
            print(" Lygiosios! Laimėjo draugystė.")
            return

        if dabartinis_zaidejas == zaidejas1:
            dabartinis_zaidejas = zaidejas2
            simbolis = "O"
        else:
            dabartinis_zaidejas = zaidejas1
            simbolis = "X"

def pagrindinis_meniu():

    while True:
        logotipas()

        print("Pasirinkite režimą:")
        print("1. Žaisti dviese")
        print("2. Išeiti")

        pasirinkimas = input("Pasirinkimas: ")

        if pasirinkimas == "1":
            zaidejas1 = input("Įvesk 1 žaidėjo vardą: ")
            zaidejas2 = input("Įvesk 2 žaidėjo vardą: ")
            zaisti(zaidejas1, zaidejas2)

        elif pasirinkimas == "2":
            print("Ačiū, kad žaidėte!")
            break

        else:
            print("Neteisingas pasirinkimas.")

if __name__ == "__main__":
    pagrindinis_meniu()
