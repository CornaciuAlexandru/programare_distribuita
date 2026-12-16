# Exemplu orientativ pentru input() si conversii 
produs = input("Denumire produs: ") 
cantitate = int(input("Cantitate (numar intreg): ")) 
pret = float(input("Pret unitar (lei): ")) 
total = cantitate * pret 
print(f"Ati comandat {cantitate} x {produs}. Total de plata: {total:.2f} lei")