facultate = {
    "ALG": {"titlu": "Algoritmica", "credite": 5, "studenti": [("Ana", 9.5), ("Vlad", 7.0), ("Mara", 8.5)]},
    "BD": {"titlu": "Baze de Date", "credite": 6, "studenti": [("Ana", 8.0), ("Radu", 4.5), ("Elena", 9.0)]},
    "PO": {"titlu": "Programare Orientata", "credite": 5, "studenti": [("Vlad", 6.5), ("Elena", 10.0)]},
}

nota = facultate["BD"]["studenti"][1][1]
print("Nota celui de-al doilea student de la BD:", nota)

curs_ia = facultate.get("IA", "Cursul IA nu exista")
print("Curs IA:", curs_ia)

facultate["PO"]["studenti"].append(("Mihai", 8.8))

facultate["RE"] = {
    "titlu": "Retele de Calculatoare",
    "credite": 5,
    "studenti": [("Ana", 9.0), ("Radu", 8.0)],
}
for cod, info in facultate.items():
    suma = 0
    buni = []  

    for nume, nota in info["studenti"]:
        suma = suma + nota
        if nota >= 8.50:
            buni.append(nume)

    medie = suma / len(info["studenti"])
    print(f"{cod} - {info['titlu']}: media = {medie:.2f} | nota >= 8.50: {buni}")