import copy

echipe_initiale = [["Ana", "Vlad"], ["Mara", "Radu"]]
echipe_alias = echipe_initiale                    
echipe_shallow = copy.copy(echipe_initiale)       
echipe_deep = copy.deepcopy(echipe_initiale)      

echipe_shallow[0].append("Sorin")                 
echipe_alias.append(["Ion", "Ioana"])            

print("Initiale:", echipe_initiale)
print("Alias   :", echipe_alias)
print("Shallow :", echipe_shallow)
print("Deep    :", echipe_deep)
print("\n--- Verificarea identitatii obiectelor (operatorul is) ---")
print("echipe_initiale is echipe_alias   :", echipe_initiale is echipe_alias)
print("echipe_initiale is echipe_shallow :", echipe_initiale is echipe_shallow)
print("echipe_initiale is echipe_deep    :", echipe_initiale is echipe_deep)
print("echipe_initiale[0] is echipe_shallow[0]:", echipe_initiale[0] is echipe_shallow[0])
print("echipe_initiale[0] is echipe_deep[0]   :", echipe_initiale[0] is echipe_deep[0])
print("\n--- Explicatii ---")
print("* Alias: ambele nume indica ACELASI obiect, deci orice modificare "
      "se vede in ambele (inclusiv noua echipa adaugata).")
print("* Shallow copy: lista principala este un obiect nou (de aceea noua echipa "
      "NU apare in shallow), dar sublistele sunt aceleasi obiecte (de aceea 'Sorin' "
      "apare si in original si in alias).")
print("* Deep copy: atat lista principala, cat si toate sublistele au fost copiate "
      "recursiv, deci echipe_deep a ramas complet neafectata de modificarile "
      "facute pe celelalte variabile.")