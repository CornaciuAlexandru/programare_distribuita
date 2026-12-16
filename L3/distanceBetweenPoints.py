import math

LIMITA_MAXIMA = 1e100


def distance(x1, y1, x2, y2):
    for valoare in (x1, y1, x2, y2):
        if not isinstance(valoare, (int, float)):
            raise TypeError("Coordonatele trebuie să fie numere.")

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def citeste_coordonata(mesaj):
    while True:
        text = input(mesaj).strip().replace(",", ".")

        if not text:
            print("Nu ați introdus nimic! Introduceți un număr.")
            continue

        try:
            valoare = float(text)
        except ValueError:
            print("Valoare invalidă! Introduceți un număr (de exemplu 3 sau -2.5).")
            continue

        if valoare != valoare or valoare in (float("inf"), float("-inf")):
            print("Valoare invalidă! Introduceți un număr obișnuit.")
            continue
        if abs(valoare) > LIMITA_MAXIMA:
            print("Numărul este prea mare. Introduceți o coordonată mai mică.")
            continue

        return valoare


def ruleaza():
    print("Primul punct (x1, y1):")
    x1 = citeste_coordonata("  x1 = ")
    y1 = citeste_coordonata("  y1 = ")

    print("Al doilea punct (x2, y2):")
    x2 = citeste_coordonata("  x2 = ")
    y2 = citeste_coordonata("  y2 = ")

    d = distance(x1, y1, x2, y2)
    print(f"Distanța dintre ({x1}, {y1}) și ({x2}, {y2}) este: {round(d, 4)}")


def vrea_sa_continue(mesaj):
    while True:
        raspuns = input(mesaj).strip().lower()

        if raspuns in ("da", "d", "yes", "y"):
            return True
        if raspuns in ("nu", "n", "no"):
            return False

        print("Răspuns invalid! Scrieți \"da\" sau \"nu\".")


def main():
    while True:
        ruleaza()
        print()

        if not vrea_sa_continue("Doriți să continuați? (da/nu): "):
            print("La revedere!")
            break
        print()


if __name__ == "__main__":
    main()
