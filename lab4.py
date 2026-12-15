#lab 4 training base on 2k dataset

import json

file_path = "data/data.json"
mantantHt = []
mantantTtc = []
dataManaged = []
somme = 0
mean_ht = 0
mean_ttc = 0
lengData = 0
ht = 0
ttc = 0
Covariance = 0
Accumulation = 0
Correlation = 0
VarianceHT = 0
VarianceTtc = 0
ecartTypeHT = 0
ecartTypeTTc = 0
with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

for item in data:
    mantantHt.append(item.get("expectedLabels" , {}).get("montantHt"))
    mantantTtc.append(item.get("expectedLabels" , {}).get("montantTtc"))

dataManaged = list(zip(mantantHt,mantantTtc))
lengData = len(dataManaged)

for x , y in list(dataManaged):
    ht += x
    ttc += y
mean_ht = round((ht / lengData),2)
mean_ttc = round((ttc / lengData),2)

for x , y in list(dataManaged):
    p_i=(x - mean_ht) * (y - mean_ttc)
    Accumulation += p_i
Covariance += round((Accumulation / lengData),2)

# Variance de population
for x , y in list(dataManaged):
    VarianceHT += pow((x - mean_ht),2) / lengData
    VarianceTtc += pow((y - mean_ttc),2) / lengData  

# Écart-type
ecartTypeHT = VarianceHT ** 0.5
ecartTypeTTc = VarianceTtc ** 0.5

#corrélation de Pearson
Correlation = round((Covariance / (ecartTypeHT * ecartTypeTTc)),2)


print(f"""  
- Nombre de factures : {lengData}
- Moyenne HT : {mean_ht}
- Moyenne TTC : {mean_ttc}
- Covariance : {Covariance}
- VarianceHT : {VarianceHT}
- VarianceTtc : {VarianceTtc}
- ecartTypeTTc : {ecartTypeTTc}
- ecartTypeHT : {ecartTypeHT}
- Correlation : {Correlation}
""")

# Machine Learning
