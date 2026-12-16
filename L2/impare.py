def ruleaza():
    while True:
        try:
            n = int(input("Introduceți numărul n (minim 1): "))
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg.")
            continue
        if n < 1:
            print("n trebuie să fie cel puțin 1.")
            continue
        break

    print(f"Numerele impare până la {n}:")
    for numar in range(1, n + 1, 2):
        print(numar)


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
