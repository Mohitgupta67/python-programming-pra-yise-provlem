# find the largest and smallest number in list without using builtin fn max of min
list = [23 , 45, 190 , 35]

lar = list[0]
sma = list[0]

for i in list:
    if i >= lar:
        lar = i
    if i <= sma:
        sma = i
    
print(lar)
print(sma)