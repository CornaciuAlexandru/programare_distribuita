def ruleaza():
    while True:
        try:
            x = int(input("Introduceți numărul x (pozitiv): "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        if x <= 0:
            print("x trebuie să fie pozitiv.")
            continue
        break

    while True:
        try:
            y = int(input("Introduceți numărul y: "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        break

    print(f"Multiplii lui {x} mai mici decât {y}:")
    for multiplu in range(x, y, x):
        print(multiplu)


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
