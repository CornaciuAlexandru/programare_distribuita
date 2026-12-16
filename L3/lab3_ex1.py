date_brute = " PRD-101:Laptop:4200; PRD-102:Mouse:120; PRD-103:Monitor:950; PRD-104:Tastatura:280; PRD-105:Casti:350 "
inregistrari = date_brute.strip().split("; ")
print("Inregistrari:", inregistrari)

denumiri = []
coduri_numerice = []
for inreg in inregistrari:
    campuri = inreg.split(":")          
    coduri_numerice.append(campuri[0][4:]) 
    denumiri.append(campuri[1])            

print("Denumiri:", denumiri)
print("Coduri numerice:", coduri_numerice)
print("Primele trei produse:", denumiri[:3])
print("Ultimele doua produse:", denumiri[-2:])
print("Produse de pe pozitii impare:", denumiri[1::2])
print("Lista in ordine inversa:", denumiri[::-1])

denumiri[1:3] = ["Mouse Wireless", "Monitor 4K"]
print("Lista actualizata:", denumiri)