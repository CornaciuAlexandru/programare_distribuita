# Exemplu orientativ pentru operatori aritmetici si f-strings 
distanta_km = 145 
consum_litri_100km = 6.4 
pret_litru = 7.25 
sute_km_complete = distanta_km // 100 
km_ramasi = distanta_km % 100 
cost_estimat = (distanta_km / 100) * consum_litri_100km * pret_litru 
print(f"Segmente complete de 100 km: {sute_km_complete}, rest: {km_ramasi} km") 
print(f"Cost estimat combustibil: {cost_estimat:.2f} lei")