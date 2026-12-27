# wap to stimulate a temperature sensor and print 'Alert' hight temperature whenever a reading is above 35 degree celcius.

import matplotlib.pyplot as plt

x =[1 , 2 , 3 , 4 , 5]
y =[20 , 30 , 40 , 50 ,100]

plt.plot(x , y , marker = 'o')
plt.xlabel("sensor")
plt.ylabel("temperature")
plt.title("graph between sensor and temperature")
for i in y:
    if i > 35:
        print("alert! high temperature:" , i , "C")
    
plt.show()