import os
import re
import runpy
import sys

RADACINA = os.path.dirname(os.path.abspath(__file__))


def gaseste_laboratoare():
    laboratoare = []
    for nume in os.listdir(RADACINA):
        cale = os.path.join(RADACINA, nume)
        if os.path.isdir(cale) and re.fullmatch(r"L\d+", nume) and gaseste_algoritmi(nume):
            laboratoare.append(nume)
    return sorted(laboratoare, key=lambda nume: int(nume[1:]))


def gaseste_algoritmi(laborator):
    folder = os.path.join(RADACINA, laborator)
    algoritmi = []
    for nume in os.listdir(folder):
        if nume.endswith(".py") and nume.lower() != "main.py":
            algoritmi.append(nume)
    return sorted(algoritmi, key=str.lower)


def alege(titlu, optiuni, text_iesire):
    while True:
        print()
        print(f"=== {titlu} ===")
        for i, optiune in enumerate(optiuni, start=1):
            print(f"{i}. {optiune}")
        print(f"0. {text_iesire}")

        alegere = input("Alege o optiune: ").strip()
        if alegere == "0":
            return None
        if alegere.isdigit() and 1 <= int(alegere) <= len(optiuni):
            return optiuni[int(alegere) - 1]
        print(f"Optiune invalida, alege un numar intre 0 si {len(optiuni)}.")


def ruleaza_algoritm(laborator, algoritm):
    folder = os.path.join(RADACINA, laborator)
    folder_vechi = os.getcwd()

    print()
    print(f"--- {laborator} / {algoritm} ---")
    os.chdir(folder)
    sys.path.insert(0, folder)
    try:
        runpy.run_path(algoritm, run_name="__main__")
    except KeyboardInterrupt:
        print()
        print("Algoritm oprit.")
    except SystemExit:
        pass
    except Exception as eroare:
        print()
        print(f"Algoritmul s-a oprit cu o eroare: {type(eroare).__name__}: {eroare}")
    finally:
        sys.path.remove(folder)
        os.chdir(folder_vechi)
    print(f"--- Gata: {algoritm} ---")


def main():
    while True:
        laboratoare = gaseste_laboratoare()
        if not laboratoare:
            print("Nu am gasit niciun laborator (foldere L1, L2, ... cu fisiere .py).")
            return

        laborator = alege("PROGRAMARE DISTRIBUITA - LABORATOARE", laboratoare, "Iesire")
        if laborator is None:
            print("La revedere!")
            return

        while True:
            algoritmi = [nume[:-3] for nume in gaseste_algoritmi(laborator)]
            algoritm = alege(f"{laborator} - ALGORITMI", algoritmi, "Inapoi")
            if algoritm is None:
                break
            ruleaza_algoritm(laborator, algoritm + ".py")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
        print("La revedere!")
