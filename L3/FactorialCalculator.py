def factorial(n):
    rezultat = 1
    for i in range(1, n + 1):
        rezultat = rezultat * i
    return rezultat


print("=== Calculator de factorial ===")

while True:
    try:
        numar = int(input("Introdu un numar intreg: "))
        break
    except ValueError:
        print("Trebuie sa introduci un numar intreg, nu litere. Incearca din nou.")

if numar < 0:
    print("Factorialul nu exista pentru numere negative.")
else:
    print(f"{numar}! = {factorial(numar)}")