import json

file_path = "data/ML/Dataset_01.json"
Surface = []
Prix = []
#valeur init
weight = 3000
bias = 10000
with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

for item in data:
    Surface.append(item.get("surface"))
    Prix.append(item.get("prix"))

def Predection(X):
    predection = [(weight * x) + bias for x in X]
    return predection

prix_p = Predection(Surface)

print(f"predection du prix : {prix_p} - les prix real : {Prix}")
predection140 = (weight * 140) + bias
print(f"predection du surface 140 m² : {predection140}")

#Erreur individuelle
def ErrorCalc(X, Y):
  error = [y - x for x, y in zip(X, Y)]
  return error

def MSE(X, Y):
    mse = sum((y - x) ** 2 for x, y in zip(X, Y)) / len(X)
    return mse

def MAE(X, Y):
  return sum(abs(y - x) for x, y in zip(X, Y)) / len(X)

error = ErrorCalc(prix_p,Prix)
mse = MSE(Prix,prix_p)
mae = MAE(Prix,prix_p)
print(error)
print(round(mse,2))
print(round(mae,2))