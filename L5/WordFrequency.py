import string


def word_frequency(text):
    curat = ""
    for litera in text.lower():
        if litera not in string.punctuation:
            curat = curat + litera

    frecventa = {}
    for cuvant in curat.split():
        if cuvant in frecventa:
            frecventa[cuvant] = frecventa[cuvant] + 1
        else:
            frecventa[cuvant] = 1
    return frecventa


def ruleaza():
    print("=== Frecventa cuvintelor ===")
    text = input("Introdu un text: ")

    print(word_frequency(text))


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
