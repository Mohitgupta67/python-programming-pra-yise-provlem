# wap to tak list of numbers and print its sum and average
list = []
n = int(input("Enter how many number you want"))
for i in range(n):
    a = int(input("Enter teh numbers"))
    list.append(a)

count = 0
add = 0

for i in list:
    count = count + 1
    add = add + i

average = add / count

print("sum is equal to" , add)
print("average is equal to" , average)