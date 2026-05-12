import matplotlib.pyplot as plt 
from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd


model = LinearRegression()

data = pd.read_csv('16bit.csv')
x= data['dmm'].values
y=data['att'].values

data1=pd.read_csv('y=x.csv')
a=data1['x'].values
b=data1['y'].values

data2=pd.read_csv('cali16bit.csv')

p= data2['dmm'].values
q=data2['att'].values

model.fit(x.reshape(-1,1),y)
x_y=model.predict(x.reshape(-1,1))

print("Slope is :",model.coef_)

print("Intercept is",model.intercept_)
plt.subplot(1,3,1)
plt.scatter(x,y,label='readings')
plt.plot(a,b,color='red')
plt.xlabel('DMM(mV)')
plt.ylabel('ATT(mV)')
plt.title('Before Calibration')
plt.legend()
plt.subplot(1,3,2)
plt.scatter(p,q,label='reading')
plt.plot(a,b,color='red')
plt.xlabel('DMM(mV)')
plt.ylabel('ATT(mV)')
plt.title('After Calibration')
plt.legend()
plt.subplot(1,3,3)

plt.scatter(x_y,y,label='readings')
plt.plot(a,b,color='red')
plt.xlabel('dmm')
plt.ylabel('att')
plt.title('Best Fit Line')
plt.legend()

plt.show()

