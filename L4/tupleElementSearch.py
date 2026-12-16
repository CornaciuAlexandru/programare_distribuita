def converteste_valoare(text):
    text = text.strip()

    if "_" in text:
        return text

    try:
        return int(text)
    except ValueError:
        pass

    try:
        numar = float(text)
    except ValueError:
        return text

    if numar != numar or numar in (float("inf"), float("-inf")):
        return text
    return numar


def creeaza_tupla(text):
    elemente = [element.strip() for element in text.split(",")]

    if any(not element for element in elemente):
        raise ValueError("Tupla conține elemente goale (verificați virgulele).")

    return tuple(converteste_valoare(element) for element in elemente)


def cauta_element(tupla, valoare):
    if valoare in tupla:
        return tupla.index(valoare)
    return -1


def citeste_tupla(mesaj):
    while True:
        text = input(mesaj).strip()

        if not text:
            print("Nu ați introdus nimic! Introduceți valori separate prin virgulă.")
            continue

        try:
            return creeaza_tupla(text)
        except ValueError as eroare:
            print(f"Valoare invalidă! {eroare}")


def citeste_valoare(mesaj):
    while True:
        text = input(mesaj).strip()

        if not text:
            print("Nu ați introdus nimic! Introduceți o valoare de căutat.")
            continue

        return converteste_valoare(text)


def ruleaza():
    tupla = citeste_tupla("Introduceți valori separate prin virgulă: ")
    valoare = citeste_valoare("Valoarea căutată: ")

    print(f"Tupla: {tupla}")

    index = cauta_element(tupla, valoare)
    if index != -1:
        print(f"{valoare} se regăsește în tuplă la indexul {index}.")
    else:
        print(f"{valoare} nu se regăsește în tuplă.")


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
