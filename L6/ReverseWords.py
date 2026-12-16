"""
Scrie o funcție reverse_words care primește o propoziție (un șir de caractere)
și returnează o propoziție nouă în care ordinea cuvintelor este inversată,
dar ordinea literelor în fiecare cuvânt rămâne aceeași.
Elimină spațiile suplimentare din propoziție dacă există.
Ex: sentence = "soricel un cu joaca se pisica", OUTPUT: "pisica se joaca cu un soricel"
"""


def reverse_words(sentence):
    cuvinte = sentence.split()
    cuvinte_inversate = cuvinte[::-1]
    return " ".join(cuvinte_inversate)


print("=== Inversarea cuvintelor ===")

while True:
    sentence = input("Introdu o propozitie: ")
    if sentence.strip() != "":
        break
    print("Propozitia nu poate fi goala. Incearca din nou.")

print(reverse_words(sentence))