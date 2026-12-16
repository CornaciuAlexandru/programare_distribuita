LIMITA_MAXIMA = 1000


def factorial(n):
    if not isinstance(n, int):
        raise TypeError("Factorialul se poate calcula doar pentru numere întregi.")
    if n < 0:
        raise ValueError("Factorialul nu este definit pentru numere negative.")

    rezultat = 1
    for i in range(2, n + 1):
        rezultat *= i

    return rezultat


def citeste_numar(mesaj):
    while True:
        text = input(mesaj).strip()

        if not text:
            print("Nu ați introdus nimic! Introduceți un număr întreg.")
            continue

        try:
            numar = int(text)
        except ValueError:
            print("Valoare invalidă! Introduceți un număr întreg (de exemplu 5).")
            continue

        if numar < 0:
            print("Factorialul nu este definit pentru numere negative. Introduceți un număr >= 0.")
            continue
        if numar > LIMITA_MAXIMA:
            print(f"Numărul este prea mare. Introduceți un număr între 0 și {LIMITA_MAXIMA}.")
            continue

        return numar


def ruleaza():
    numar = citeste_numar("Introduceți un număr întreg: ")
    print(f"{numar}! = {factorial(numar)}")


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
