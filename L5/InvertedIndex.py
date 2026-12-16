def inverted_index(documents):
    index = {}
    for i in range(len(documents)):
        for cuvant in documents[i].lower().split():
            if cuvant not in index:
                index[cuvant] = set()
            index[cuvant].add(i)
    return index


def ruleaza():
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


def vrea_sa_continue(mesaj):
    while True:
        raspuns = input(mesaj).strip().lower()

        if raspuns in ("da", "d", "yes", "y"):
            return True
        if raspuns in ("nu", "n", "no"):
            return False

        print("Răspuns invalid! Scrieți \"da\" sau \"nu\".")


def main():
    while True:
        ruleaza()
        print()

        if not vrea_sa_continue("Doriți să continuați? (da/nu): "):
            print("La revedere!")
            break
        print()


if __name__ == "__main__":
    main()
