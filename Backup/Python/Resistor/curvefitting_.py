import matplotlib.pyplot as plt 
from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd




data=pd.read_csv('calRead.csv')
x=data['dmm'].values
y=data['att'].values

data1=pd.read_csv('y=x.csv')
a=data1['x'].values
b=data1['y'].values

data2=pd.read_csv('newPS.csv')
p=data2['dmm'].values
q=data2['att'].values

data3=pd.read_csv('Sample2.csv')
t=data3['dmm'].values
s=data3['att'].values




plt.subplot(1,3,2)

plt.scatter(x,y,label="Readings")
plt.plot(a,b,color='red',label='Fitting curve')


plt.xlabel('DMM(mV)')
plt.ylabel('ATT(mV)')
plt.title('After Calibration')



plt.legend()

plt.subplot(1,3,1)
plt.scatter(p,q,label="Readings")
plt.plot(a,b,color='red',label='fitting curve')



plt.xlabel('DMM(mV)')
plt.ylabel('ATT(mV)')
plt.title('Before Calibration')

plt.legend()


plt.subplot(1,3,3)
plt.scatter(t,s,label='Readings')
plt.plot(a,b,label='y=x line',color='red')
plt.xlabel('dmm')
plt.ylabel('att')
plt.title('2 samples')
plt.legend()

plt.show()



