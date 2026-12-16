data = [12, 15, 18, 10, 22, 30, 17, 25, 14, 19]
data2 = []

def Mean():
    mean = 0
    n = len(data)
    base = 0
    for x in data:
        base += x
    mean = base / n
    print(f"mean = {mean}")
    return mean

def Minimum():
    base = data[0]
    for num in data:
        if num < base:
            base = num
            mini_pos = data.index(num)

    print(f"mini = {base}")
    return base
        
def Maximum():
    base = data[0]
    for num in data:
        if num > base:
            base = num
           
    print(f"max = {base}")
    return base

#Range = Highest value − Lowest value

def Range():
    mini = Minimum()
    maxi = Maximum()
    rangi = maxi - mini
    print(f"rang = {rangi}")

def Median():
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
            
    mid = n // 2
    if n % 2 == 1:
        return data[mid]
    else:
        return (data[mid - 1] + data[mid]) / 2       


def SquaredDifferences():
    mean = Mean()
    for n in data:
        data2.append(pow((n - mean),2))

def SumOfSquares():
    base = 0
    for x in data2:
        base += x
    print(base)
    return base

SquaredDifferences()
SumOfSquares()

def Variance():
    leng = len(data2)
    x = SumOfSquares()
    varience = x / (leng)
    StandardDeviation = varience ** 0.5
    print(f"varience = {varience}, StandardDeviation = {StandardDeviation}")

Variance()

