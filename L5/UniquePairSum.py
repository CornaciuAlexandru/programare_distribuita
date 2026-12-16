def unique_pair_sum(numbers, target):
    perechi = set()
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                a = min(numbers[i], numbers[j])
                b = max(numbers[i], numbers[j])
                perechi.add((a, b))
    return perechi


def ruleaza():
    print("=== Perechi unice cu suma data ===")

    while True:
        text = input("Introdu numere separate prin virgula (ex: 1, 2, 3, 4): ")
        try:
            numbers = []
            for bucata in text.split(","):
                numbers.append(int(bucata))
            break
        except ValueError:
            print("Introdu doar numere intregi separate prin virgula. Incearca din nou.")

    while True:
        try:
            target = int(input("Introdu valoarea tinta: "))
            break
        except ValueError:
            print("Trebuie sa introduci un numar intreg. Incearca din nou.")

    rezultat = unique_pair_sum(numbers, target)

    if len(rezultat) == 0:
        print("Nu exista nicio pereche cu suma", target)
    else:
        print(rezultat)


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
