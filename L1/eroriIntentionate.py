# eroriIntentionate.py - Script cu 4 erori intentionate de depanat
nota1 = input("Introduceti prima nota: ")
nota2 = 8.0
nota3 = "7.5"
media = (float(nota1) + nota2 + float(nota3)) / 3
print(f"Media finala este: {media:.2f}")
if media >= 5.0:
    print("Promovat")