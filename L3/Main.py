import runpy


while True:
    print()
    print("=== MENIU ===")
    print("1. Verificator de palindroame")
    print("2. Calculator de factorial")
    print("3. Distanta dintre doua puncte")
    print("0. Iesire")
    alegere = input("Alege o optiune: ")

    if alegere == "1":
        runpy.run_path("PalindromeChecker.py", run_name="__main__")
    elif alegere == "2":
        runpy.run_path("FactorialCalculator.py", run_name="__main__")
    elif alegere == "3":
        runpy.run_path("DistanceBetweenPoints.py", run_name="__main__")
    elif alegere == "0":
        print("La revedere!")
        break
    else:
        print("Optiune invalida, alege 1, 2, 3 sau 0.")