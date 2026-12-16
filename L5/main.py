import runpy
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

while True:
    print()
    print("=== MENIU LAB 5 ===")
    print("1. Frecventa cuvintelor")
    print("2. Perechi unice cu suma data")
    print("3. Index inversat")
    print("0. Iesire")
    alegere = input("Alege o optiune: ")

    if alegere == "1":
        runpy.run_path("WordFrequency.py", run_name="__main__")
    elif alegere == "2":
        runpy.run_path("UniquePairSum.py", run_name="__main__")
    elif alegere == "3":
        runpy.run_path("InvertedIndex.py", run_name="__main__")
    elif alegere == "0":
        print("La revedere!")
        break
    else:
        print("Optiune invalida, alege 1, 2, 3 sau 0.")