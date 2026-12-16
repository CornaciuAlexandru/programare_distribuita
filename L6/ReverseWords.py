"""
Scrie o funcție reverse_words care primește o propoziție (un șir de caractere)
și returnează o propoziție nouă în care ordinea cuvintelor este inversată,
dar ordinea literelor în fiecare cuvânt rămâne aceeași.
Elimină spațiile suplimentare din propoziție dacă există.
Ex: sentence = "soricel un cu joaca se pisica", OUTPUT: "pisica se joaca cu un soricel"
"""


def reverse_words(sentence):
    cuvinte = sentence.split()
    cuvinte_inversate = cuvinte[::-1]
    return " ".join(cuvinte_inversate)


def ruleaza():
    print("=== Inversarea cuvintelor ===")

    while True:
        sentence = input("Introdu o propozitie: ")
        if sentence.strip() != "":
            break
        print("Propozitia nu poate fi goala. Incearca din nou.")

    print(reverse_words(sentence))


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
