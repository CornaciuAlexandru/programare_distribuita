import string


def word_frequency(text):
    curat = ""
    for litera in text.lower():
        if litera not in string.punctuation:
            curat = curat + litera

    frecventa = {}
    for cuvant in curat.split():
        if cuvant in frecventa:
            frecventa[cuvant] = frecventa[cuvant] + 1
        else:
            frecventa[cuvant] = 1
    return frecventa


print("=== Frecventa cuvintelor ===")
text = input("Introdu un text: ")

print(word_frequency(text))