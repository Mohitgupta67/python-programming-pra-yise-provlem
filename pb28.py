# wap to print all even number from a list of numbers  using list slicing and a loop

list = []

a = int(input("Entered how many elements you want"))

for k in range(a):
    n = int(input())
    list.append(n)
print(list[0:len(list):1])