puncte = [("Depozit", 45.79, 24.15), ("Client A", 45.81, 24.18), ("Client B", 45.75, 24.12)]

for nume, lat, lon in puncte:
    print(f"{nume}: lat={lat}, lon={lon}")

try:
    puncte[0][1] = 50.00   
except TypeError as e:
    print("TypeError:", e)
    print("Tuplurile sunt imutabile - nu se pot modifica elementele lor.")

atelier_python = ["Andrei", "Elena", "Mihai", "Elena", "Cristina"]
atelier_sql = ["Mihai", "Cristina", "Radu", "Ioana", "Radu"]

set_python = set(atelier_python)
set_sql = set(atelier_sql)
print("Python (fara duplicate):", set_python)
print("SQL (fara duplicate):", set_sql)
print("Reuniune (toti participantii unici):", set_python | set_sql)
print("Intersectie (la ambele ateliere):", set_python & set_sql)
print("Doar la Python:", set_python - set_sql)
print("Diferenta simetrica (un singur atelier):", set_python ^ set_sql)