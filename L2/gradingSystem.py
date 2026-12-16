def ruleaza():
    while True:
        try:
            scor = float(input("Introduceți scorul procentual (0-100): ").strip().replace(",", "."))
        except ValueError:
            print("Valoare invalidă! Introduceți un alt numar.")
            continue

        if scor != scor or scor < 0 or scor > 100:
            print("Scorul trebuie să fie între 0 și 100.")
            continue

        break

    if scor >= 90:
        print("Nota A")
    elif scor >= 80:
        print("Nota B")
    elif scor >= 70:
        print("Nota C")
    elif scor >= 60:
        print("Nota D")
    else:
        print("Nota F")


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
