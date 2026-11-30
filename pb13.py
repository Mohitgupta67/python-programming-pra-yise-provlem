# for leap year 

a = int(input("number:"))

if(a % 400 == 0):
   print("leap year")
elif(a % 100 == 0):
   print(" not leap year")
elif(a % 4 == 0):
   print("not leap year")

else:
   print("not leap year")