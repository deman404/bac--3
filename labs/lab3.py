ages = [18, 25, 32, 45, 60, 72]
salaries = [2500, 4000, 6500, 9000, 15000, 22000]
ages2 = []
salaries2 = []
meanAge = 0
meanSalarie = 0
part1 = []
part2 = []
#Population covariance
def Mean():
    n = len(ages)
    base = 0
    for x in ages:
        base += x
    meanAge = base / n
    return meanAge

def MeanS():
    n = len(salaries)
    base = 0
    for x in salaries:
        base += x
    meanSalarie = base / n
    return meanSalarie

meanAge = Mean()
meanSalarie = MeanS()

print(f"mean age : {meanAge} - mean salaria : {meanSalarie}")

def cov():
    ageLen = len(ages)
    salaraieLen = len(salaries)
    a = 0
    b = 0
    SumPart1= 0
    SumPart2 = 0
    for age in ages:
        a += (age - meanAge)
        part1.append(a)
    
    for salarie in salaries:
        b += (salarie - meanSalarie)
        part2.append(b)

    print(f"part 1 : {part1} - part 2 : {part2}")
    for p in part1:
        SumPart1 += p
    for p2 in part2:
        SumPart2 += p2

    covarience = (SumPart1 * SumPart2) / (ageLen + salaraieLen)
    print(covarience)
    

cov()

#Pearson correlation
def PearsonCorrelation():
    ageBase = 0
    for age in ages:
        ages2.append(pow((age - meanAge),2))
        ageBase += age
        leng = len(ages2)
    x = ageBase
    varienceAge = x / (leng)
    StandardDeviationAge = varienceAge ** 0.5

    salairaBase = 0
    for salaria in salaries:
        salaries2.append(pow((salaria - meanSalarie),2))
        salairaBase += salaria
        leng = len(salaries2)
    x = salairaBase
    varienceSalaria = x / (leng)
    StandardDeviationSalaria = varienceSalaria ** 0.5
    covar= cov()
    Correlation  = covar / (StandardDeviationSalaria * StandardDeviationAge)
    print(Correlation)
