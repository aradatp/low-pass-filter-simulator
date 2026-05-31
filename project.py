import matplotlib.pyplot as plt
from math import sqrt
import pandas as pd
import numpy as np
from numpy import random




x = np.linspace(0,6*np.pi,300)
y = np.sin(x)


y1 = 5*np.sin(x) + np.random.rand(300)
a = y1.sum()/300
interval = np.pi*6/300


coli1 = []
coli2 = []


for i in range(300):
    constant=0
   
    for j in range(300):
        constant = constant+ interval*np.cos(i*x[j])*y1[j]
    coli1.append(constant/(3*np.pi))


for i in range(300):
    constant = 0
    for j in range(300):
        constant = constant + interval*np.sin(i*x[j])*y1[j]
    coli2.append(constant/(3*np.pi))
   
y2 = []


for i in range(300):
    yval = a
    for j in range(1,151):
        yval = yval + coli1[j]*np.cos(j*x[i]) + coli2[j] * np.sin(j*x[i])
    y2.append(yval)
y3 = []


for i in range(300):
    yval = a
    for j in range(1,300):
        yval = yval + (coli1[j]*np.cos(j*x[i]) + coli2[j] * np.sin(j*x[i]))*((1/(2*np.pi*j*50*0.000001))/(sqrt(1000**2+(1/(2*np.pi*j*50*0.000001))**2)))
    y3.append(yval)




   
plt.plot(x,y1)
plt.plot(x,y2)
plt.plot(x,y3)
plt.show()
       

