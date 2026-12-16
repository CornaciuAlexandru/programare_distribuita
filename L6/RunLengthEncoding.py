def run_length_encoding(text):
    if text == "":
        return ""

    rezultat = ""
    numar = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            numar = numar + 1
        else:
            rezultat = rezultat + text[i - 1] + str(numar)
            numar = 1

    rezultat = rezultat + text[-1] + str(numar)
    return rezultat


print("=== Run-Length Encoding ===")

while True:
    text = input("Introdu un text: ")
    if text != "":
        break
    print("Textul nu poate fi gol. Incearca din nou.")

print(run_length_encoding(text))