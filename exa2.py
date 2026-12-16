import json
import math

file_path = "data/TP_final_datasets/02_immobilier.json"

Surface = []
Prix = []
Distance_centre_km = []

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

for item in data:
    Surface.append(item.get("surface"))
    Prix.append(item.get("prix"))
    Distance_centre_km.append(item.get("distance_centre_km"))

# 1. Moyennes (sans arrondi intermédiaire pour garder la précision)
meanSurface = sum(Surface) / len(Surface)
meanPrix = sum(Prix) / len(Prix)
meanDistance = sum(Distance_centre_km) / len(Distance_centre_km)

# 2. Variances
varienceSurface = sum((s - meanSurface) ** 2 for s in Surface) / len(Surface)
variencePrix = sum((p - meanPrix) ** 2 for p in Prix) / len(Prix)
varienceDistance = sum((d - meanDistance) ** 2 for d in Distance_centre_km) / len(Distance_centre_km)

# 3. Écarts-types
ecartSurface = varienceSurface ** 0.5
ecartPrix = variencePrix ** 0.5
ecartDistance = varienceDistance ** 0.5

# 4. Normalisation Min-Max (Surfaces)
min_s = min(Surface)
max_s = max(Surface)
etendue = max_s - min_s
normalisation_minmax = [(s - min_s) / etendue for s in Surface]

# 5. Standardisation Z-score (Prix)
zScore = [(p - meanPrix) / ecartPrix for p in Prix]

# 6. Normalisation décimale (Prix)
ValeurAbsolueMaximale = max(abs(p) for p in Prix)
power = len(str(int(ValeurAbsolueMaximale))) if ValeurAbsolueMaximale >= 1 else 0
normalisation_decimal = [p / pow(10, power) for p in Prix]

# 7. Vérifications Z-score (moyenne ≈ 0 et écart-type ≈ 1)
moyenne_std = sum(zScore) / len(zScore)
est_proche_zero = math.isclose(moyenne_std, 0.0, abs_tol=1e-9)

varienceStandar = sum((z - moyenne_std) ** 2 for z in zScore) / len(zScore)
ecartStandar = varienceStandar ** 0.5
ecart_proche_un = math.isclose(ecartStandar, 1.0, abs_tol=1e-9)

# 8. Restauration des valeurs originales après chaque transformation
surfaces_restaurees_minmax = [round((n * etendue) + min_s, 2) for n in normalisation_minmax]
prix_restaures_zscore = [round((z * ecartPrix) + meanPrix, 2) for z in zScore]
prix_restaures_decimal = [round(d * pow(10, power), 2) for d in normalisation_decimal]

# Affichage propre
print(f"""
--- STATISTIQUES ---
- Mean surface : {round(meanSurface, 2)} | Variance : {round(varienceSurface, 4)} | Écart-type : {round(ecartSurface, 2)}
- Mean prix    : {round(meanPrix, 2)} | Variance : {round(variencePrix, 4)} | Écart-type : {round(ecartPrix, 2)}
- Mean dist.   : {round(meanDistance, 2)} | Variance : {round(varienceDistance, 4)} | Écart-type : {round(ecartDistance, 2)}

--- TRANSFORMATIONS ---
- Min-Max (Surfaces) : {[round(x, 4) for x in normalisation_minmax]}
- Z-score (Prix)     : {[round(x, 4) for x in zScore]}
- Décimale (Prix)    : {[round(x, 4) for x in normalisation_decimal]}

--- VÉRIFICATIONS Z-SCORE ---
- Moyenne standardisée : {moyenne_std} -> Proche de 0 ? {est_proche_zero}
- Écart-type standardisé : {ecartStandar} -> Proche de 1 ? {ecart_proche_un}

--- RESTAURATIONS ---
- Surfaces (depuis Min-Max)  : {surfaces_restaurees_minmax}
- Prix (depuis Z-score)      : {prix_restaures_zscore}
- Prix (depuis Décimale)     : {prix_restaures_decimal}
""")
