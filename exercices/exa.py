#Analyse des salaires

import json

file_path = "data/TP_final_datasets/01_salaires.json"

#--------------------
emploiyer = 0
Salaire = []
Age = []
#--------------------
sommeSalaire = 0
sommeAge = 0
#--------------------
meanSalaire = 0
meanAge = 0
#--------------------
medianSalaire = 0
effictifeTotal = 0
#-------------------
salaireMin = 0
salaireMax = 0
#-------------------
etendue = 0
#-------------------
varience = 0 
#-------------------
ecartype = 0
#-------------------
pourcentage = 0
#-------------------
moyen30 = 0

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

for item in data:
    Salaire.append(item.get("salaire"))
    Age.append(item.get("age"))

# - Calculer le nombre d'employés.
emploiyer = len(data)

# - Calculer la moyenne des âges et des salaires.
for salaire in Salaire:
    sommeSalaire += salaire
meanSalaire = round((sommeSalaire / len(Salaire)),2)
for age in Age:
    sommeAge += age
meanAge = round((sommeAge / len(Age)),2)

# - Calculer la médiane des salaires.
SalaireSorted = sorted(Salaire)
n = len(SalaireSorted)

if n % 2 == 0:
    print("pair")
    x1 = SalaireSorted[(n // 2) - 1]
    x2 = SalaireSorted[n // 2]
    medianSalaire = (x1 + x2) / 2
else:
    medianSalaire = SalaireSorted[n // 2]

print(medianSalaire)


# - Trouver le salaire minimum et maximum.
salaireMin = min(SalaireSorted)
salaireMax = max(SalaireSorted)

# - Calculer l'étendue des salaires.
etendue = salaireMax - salaireMin

# - Calculer la variance de population des salaires.
baseVar = 0
for salaire in Salaire:
    baseVar += (salaire - meanSalaire) ** 2
varience = round((baseVar / len(Salaire)),4)

# - Calculer l'écart-type des salaires.
ecartype = varience ** 0.5

# - Calculer le pourcentage des employés gagnant plus de 10 000 DH.

salaireGrand = []
for salaire in Salaire:
    if salaire > 10000:
        salaireGrand.append(salaire)
    else:
        continue
pourcentage = (len(salaireGrand) / len(Salaire)) * 100

# - Calculer le salaire moyen des employés âgés de moins de 30 ans.
salaire30 = 0 
lensalaire30 = 0
for dt in data:
    if dt.get("age") < 30:
        salaire30 += dt.get("salaire")
        lensalaire30 += 1
    else : continue

moyen30 = round((salaire30 / lensalaire30),2)



# - Result
print(
f"""
- emploiyer count : {emploiyer}
- mean salaire : {meanSalaire}
- mean age : {meanAge}
- medianSalaire : {medianSalaire}
- etendue : {etendue}
- effictive totale : {effictifeTotal}
- salaire min : {salaireMin}
- salaire max : {salaireMax}
- varience : {varience}
- ecart type : {ecartype}
- pourcentage des employés gagnant plus de 10 000 DH : {pourcentage} %
- le salaire moyen des employés âgés de moins de 30 ans : {moyen30}
"""
)