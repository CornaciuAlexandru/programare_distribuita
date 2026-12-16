def is_palindrome(text):
    curat = text.replace(" ", "").lower()
    return curat == curat[::-1]


print("=== Verificator de palindroame ===")

while True:
    text = input("Introdu un text: ")
    if text.strip() != "":
        break
    print("Textul nu poate fi gol. Incearca din nou.")

print(is_palindrome(text))