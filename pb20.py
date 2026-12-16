# waf to calculate simple interest where the rate has a default value of 5 percent call it with and without rate.

def moh(p , t , r=5):
   
    z = (p*r*t) / 100

    return z 

print(moh(100  , 2))

print(moh(100 , 2 , 10))