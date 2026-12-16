def converteste_in_lista(text):
    elemente = [element.strip() for element in text.split(",")]

    if any(not element for element in elemente):
        raise ValueError("Lista conține elemente goale (verificați virgulele).")

    numere = []
    for element in elemente:
        if "_" in element:
            raise ValueError(f"\"{element}\" nu este un număr întreg.")
        try:
            numere.append(int(element))
        except ValueError:
            raise ValueError(f"\"{element}\" nu este un număr întreg.")

    return numere


def elimina_duplicate(numere):
    vazute = set()
    unice = []

    for numar in numere:
        if numar not in vazute:
            vazute.add(numar)
            unice.append(numar)

    return unice


def citeste_lista(mesaj):
    while True:
        text = input(mesaj).strip()

        if not text:
            print("Nu ați introdus nimic! Introduceți numere separate prin virgulă.")
            continue

        try:
            return converteste_in_lista(text)
        except ValueError as eroare:
            print(f"Valoare invalidă! {eroare}")


def ruleaza():
    numere = citeste_lista("Introduceți o listă de numere separate prin virgulă: ")
    unice = elimina_duplicate(numere)

    print("Lista fără duplicate: " + ", ".join(str(numar) for numar in unice))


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
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
        print("Program întrerupt. La revedere!")
