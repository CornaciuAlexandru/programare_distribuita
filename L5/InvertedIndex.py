def inverted_index(documents):
    index = {}
    for i in range(len(documents)):
        for cuvant in documents[i].lower().split():
            if cuvant not in index:
                index[cuvant] = set()
            index[cuvant].add(i)
    return index


print("=== Index inversat ===")
print("Scrie documentele, unul pe rand. Apasa Enter pe un rand gol cand ai terminat.")

documents = []
while True:
    linie = input(f"Document {len(documents)}: ")
    if linie.strip() == "":
        if len(documents) == 0:
            print("Trebuie sa introduci cel putin un document.")
            continue
        break
    documents.append(linie)

index = inverted_index(documents)

print()
for cuvant in index:
    print(f"{cuvant}: {index[cuvant]}")