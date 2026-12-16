def ruleaza():
    print("=" * 30)
    print("Carte: Ion", "An: 1920", sep=" | ")
    print("Carte: Morometii", "An: 1955", sep=" | ")
    print("=" * 30)
    print("Status: Gata", end=" ")
    print("[OK]")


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
