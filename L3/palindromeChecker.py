def is_palindrome(word):
    if not isinstance(word, str):
        return False

    cuvant = word.strip().casefold()
    if not cuvant:
        return False

    n = len(cuvant)
    for i in range(n // 2):
        if cuvant[i] != cuvant[n - i - 1]:
            return False

    return True


def citeste_cuvant(mesaj):
    while True:
        cuvant = input(mesaj).strip()

        if not cuvant:
            print("Nu ați introdus nimic! Introduceți un cuvânt.")
            continue
        if " " in cuvant or "\t" in cuvant:
            print("Introduceți un singur cuvânt, fără spații.")
            continue
        if not cuvant.isalpha():
            print("Cuvântul trebuie să conțină doar litere (fără cifre sau simboluri).")
            continue

        return cuvant


def ruleaza():
    cuvant = citeste_cuvant("Introduceți un cuvânt: ")

    if is_palindrome(cuvant):
        print(f"\"{cuvant}\" este palindrom.")
    else:
        print(f"\"{cuvant}\" nu este palindrom.")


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
