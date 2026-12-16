def is_palindrome(text):
    curat = text.replace(" ", "").lower()
    return curat == curat[::-1]


def ruleaza():
    print("=== Verificator de palindroame ===")

    while True:
        text = input("Introdu un text: ")
        if text.strip() != "":
            break
        print("Textul nu poate fi gol. Incearca din nou.")

    print(is_palindrome(text))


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
