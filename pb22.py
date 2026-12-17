# for reverse and check for palindrome

n = 121
original = n
rev = 0
while n > 0:
    temp = n % 10
    rev =  rev * 10 + temp
    n = n // 10 

print("the reverse number is" , rev)    
if rev == original:
    print("it is a palindrome")
else:
    print("it is not palindrome")