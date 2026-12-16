# eroriIntentionate.py - Script cu 4 erori intentionate de depanat


def ruleaza():
    nota1 = input("Introduceti prima nota: ")
    nota2 = 8.0
    nota3 = "7.5"
    media = (float(nota1) + nota2 + float(nota3)) / 3
    print(f"Media finala este: {media:.2f}")
    if media >= 5.0:
        print("Promovat")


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
