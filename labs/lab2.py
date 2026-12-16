ages = [18, 25, 32, 45, 60, 72]
salaries = [2500, 4000, 6500, 9000, 15000, 22000]
ages2 = []
decimalScalling = []
zscore = []
def MinMaxNormalization():
    
    min = ages[0]
    for num in ages:
        if num < min:
            min = num
    max = ages[0]
    for num in ages:
        if num > max:
            max = num

    normalize = []
    for age in ages:
        scall = (age - min) / (max - min)
        normalize.append(scall)

    return normalize

def Mean():
    mean = 0
    n = len(ages)
    base = 0
    for x in ages:
        base += x
    mean = base / n
    return mean

def SquaredDifferences():
    mean = Mean()
    for n in ages:
        ages2.append(pow((n - mean),2))

def SumOfSquares():
    base = 0
    for x in ages2:
        base += x
    return base

SquaredDifferences()
SumOfSquares()

def Variance():
    leng = len(ages2)
    x = SumOfSquares()
    varience = x / (leng)
    StandardDeviation = varience ** 0.5
    return StandardDeviation


def ZScore():
    mean = Mean()
    varience = Variance()
    for age in ages:
        score = (age - mean) / varience
        zscore.append(score)
    
    return zscore
ZScore()
def DecimalScalling():
    max = ages[0]
    for num in ages:
        if num > max:
            max = num

    power = len(str(max))
    j = pow(10,power)

    for age in ages:
        Divide = age / j
        decimalScalling.append(Divide)
    print(decimalScalling)
    return decimalScalling


def ReverseZscore():
    Recovered = []
    standar = Variance()
    mean = Mean()
    for z in zscore:
        rev = z * standar + mean
        Recovered.append(rev)
    print(Recovered)
ReverseZscore()

def ReverseMinMax():
    Recovered = []
    normalise = MinMaxNormalization()
    min = ages[0]
    for num in ages:
        if num < min:
            min = num
    max = ages[0]
    for num in ages:
        if num > max:
            max = num
    for n in normalise:
        rev = n * (max - min) + min
        Recovered.append(rev)
    print(Recovered)
ReverseMinMax()