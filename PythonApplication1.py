import math
import matplotlib.pyplot as plt
import json
import os
x1=-10
x2=10
dx=0.1
n=int((x2-(x1))/dx)+1
x=[]
y=[]
for i in range(n):
    x_now= x1+i*dx
    y_now= math.sin(3*math.pi*x_now)**3+(x_now-1)**2*(1+math.sin(3*math.pi)**2)
    x.append(x_now)
    y.append(y_now)
if not os.path.exists("results"):
    os.makedirs("results")
json1={"x" : x,"y" : y}
with open("results/results.json", "w") as file:
    json.dump(json1, file, indent=4)
plt.plot(x,y)
plt.show()
