# wap to count the frequency of each element in tuple

tup = (1 , 2 , 3 , 3 , 4)

i = 0
count = 0
j = 0

while i<len(tup):
    
    while j < len(tup):
        if tup[i] == tup[j]:
            count = count+1

        j = j+1    
           
        

    i = i+1
print(tup[i] , count)