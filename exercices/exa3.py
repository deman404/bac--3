# Analyse financière des factures 14:32

#get data from json file
import json 
import math

Montant_ht = []
Montant_ttc = []
Taux_tva = []

file_path = "data/TP_final_datasets/03_factures.json"

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

for item in data:
    Montant_ht.append(item.get("montant_ht"))
    Montant_ttc.append(item.get("montant_ttc"))
    Taux_tva.append(item.get("taux_tva"))

# - Calculer les moyennes HT et TTC
meanMontant_ht = sum(Montant_ht) / len(Montant_ht)
meanMontant_ttc = sum(Montant_ttc) / len(Montant_ttc)
meanTaux_tva = sum(Taux_tva) / len(Taux_tva)

# - Calculer leurs variances et leurs écarts-types
varienceMontant_ht = sum((s - meanMontant_ht) ** 2 for s in Montant_ht) / len(Montant_ht)
varienceMontant_ttc = sum((p - meanMontant_ttc) ** 2 for p in Montant_ttc) / len(Montant_ttc)
varienceTaux_tva = sum((d - meanTaux_tva) ** 2 for d in Taux_tva) / len(Taux_tva)

ecartMontant_ht = varienceMontant_ht ** 0.5
ecartMontant_ttc = varienceMontant_ttc ** 0.5
ecartTaux_tva = varienceTaux_tva ** 0.5

# - Calculer la covariance HT/TTC
covariance = sum(
    (ht - meanMontant_ht) * (ttc - meanMontant_ttc)
    for ht, ttc in zip(Montant_ht, Montant_ttc)
) / len(data)
cov_ht_tva = sum((ht - meanMontant_ht) * (tva - meanTaux_tva) for ht, tva in zip(Montant_ht, Taux_tva)) / len(data)
cov_ht_ttc = sum((ht - meanMontant_ht) * (ttc - meanMontant_ttc) for ht , ttc in zip(Montant_ht, Montant_ttc)) / len(data)
cov_ttc_tva = sum((ttc - meanMontant_ttc) * (tva - meanTaux_tva) for ttc , tva in zip(Montant_ht, Taux_tva)) / len(data)

# - Calculer la corrélation de Pearson HT/TTC
Correlation = covariance / (ecartMontant_ht * ecartMontant_ttc)

# - Calculer la corrélation entre HT et taux de TVA
if ecartMontant_ht == 0 or ecartTaux_tva == 0:
    correlation = None
    print("Corrélation indéfinie (l'une des variables est constante).")
else:
    correlation = cov_ht_tva / (ecartMontant_ht * ecartTaux_tva)
    print(f"Corrélation HT / Taux TVA : {round(correlation, 4)}")

# - Calculer la corrélation entre TTC et taux de TVA

if ecartMontant_ttc == 0 or meanTaux_tva == 0:
    correlation = None
    print("Corrélation indéfinie (l'une des variables est constante).")
else:
    correlation = cov_ttc_tva / (ecartMontant_ttc * meanTaux_tva)
    print(f"Corrélation ttc / tva : {round(correlation, 4)}")

# - Identifier la paire de variables présentant la plus forte corrélation linéaire en valeur absolue.
