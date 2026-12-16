import runpy
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

while True:
    print()
    print("=== MENIU LAB 6 ===")
    print("1. Inversarea cuvintelor")
    print("2. Verificator de palindroame")
    print("3. Run-Length Encoding")
    print("0. Iesire")
    alegere = input("Alege o optiune: ")

    if alegere == "1":
        runpy.run_path("ReverseWords.py", run_name="__main__")
    elif alegere == "2":
        runpy.run_path("IsPalindrome.py", run_name="__main__")
    elif alegere == "3":
        runpy.run_path("RunLengthEncoding.py", run_name="__main__")
    elif alegere == "0":
        print("La revedere!")
        break
    else:
        print("Optiune invalida, alege 1, 2, 3 sau 0.")