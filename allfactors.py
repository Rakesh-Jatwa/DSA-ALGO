
from math import sqrt
num = 36

# sq = sqrt(25)
factors = []
for i in range(1, int(sqrt(num)) + 1):
    if num % i == 0:
        factors.append(i)   
        # 2 =36   36//2 =18
    if num//i != i:
        factors.append(num//i)    

print(factors)