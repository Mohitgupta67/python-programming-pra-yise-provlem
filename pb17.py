# plotting graph by using matplotlib 

import matplotlib.pyplot as plt

x = [1 , 2 ,3 , 4 ]
y = [10 , 20 , 30 , 40]

plt.plot(x,y , marker = '0')

plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("simple line graph")

plt.show()