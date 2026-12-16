def run_length_encoding(text):
    if text == "":
        return ""

    rezultat = ""
    numar = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            numar = numar + 1
        else:
            rezultat = rezultat + text[i - 1] + str(numar)
            numar = 1

    rezultat = rezultat + text[-1] + str(numar)
    return rezultat


def ruleaza():
    print("=== Run-Length Encoding ===")

    while True:
        text = input("Introdu un text: ")
        if text != "":
            break
        print("Textul nu poate fi gol. Incearca din nou.")

    print(run_length_encoding(text))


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
