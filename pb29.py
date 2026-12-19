# wap to remove dulplicate element from a list taking by user

list = []

a = int(input("Entered how many elements you want"))

for k in range(a):
    n = int(input())
    list.append(n)

i = 0
while i < len(list):
    j = i + 1

    while j < len(list):
        if list[i] == list[j]:
            list.pop(list[j])
        else:
            j=j+1

    i = i+1
print(list)