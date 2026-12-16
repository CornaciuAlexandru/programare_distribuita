def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


print("=== Verificator de palindroame ===")
cuvant = input("Introdu un cuvant: ")

if is_palindrome(cuvant):
    print(f"'{cuvant}' este palindrom.")
else:
    print(f"'{cuvant}' NU este palindrom.")