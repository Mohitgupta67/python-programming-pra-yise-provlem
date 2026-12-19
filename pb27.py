# wap to convert list into tuple and tuple into list and show tup are imutable.
list1 = [2 , 3 , 4 , 5 , 6, 7]

newtup = tuple(list1)

tup = (10 , 20 , 30 , 40 , 50 , 60)

newlist = list(tup)

print(newtup)
print(newlist)

newtup[0] = 2 # it show error because tuple is immutable