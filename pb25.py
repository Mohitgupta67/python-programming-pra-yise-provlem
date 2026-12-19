# wap to remove duplicate elements

list = [1 , 2 , 2 , 2 , 5]
i = 0
while i < len(list):
    j = i + 1

    while j < len(list):
        if list[i] == list[j]:
            list.pop(j)
        j = j + 1
    i = i+1
print(list)