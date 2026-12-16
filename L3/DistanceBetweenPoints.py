import math


def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def citeste_numar(mesaj):
    while True:
        try:
            return float(input(mesaj))
        except ValueError:
            print("Trebuie sa introduci un numar. Incearca din nou.")


print("=== Distanta dintre doua puncte ===")
x1 = citeste_numar("Punctul 1 - x1: ")
y1 = citeste_numar("Punctul 1 - y1: ")
x2 = citeste_numar("Punctul 2 - x2: ")
y2 = citeste_numar("Punctul 2 - y2: ")

d = distance(x1, y1, x2, y2)
print(f"Distanta dintre ({x1}, {y1}) si ({x2}, {y2}) este {d:.2f}")