import matplotlib.pyplot as plt 
import pandas as pd
from sklearn.linear_model import LinearRegression
from scipy.optimize import curve_fit
import numpy as np


model = LinearRegression()

data = pd.read_csv('esp32.csv')
x=data['dmm'].values
y=data['esp'].values

data2 =pd.read_csv('y=x.csv')
a=data2['x'].values
b=data2['y'].values

model.fit(x.reshape(-1,1),y)
x_y=model.predict(x.reshape(-1,1))

datay=pd.read_csv('espAfterCal.csv')
c=datay['dmm'].values
v=datay['esp'].values

plt.subplot(1,3,1)
plt.scatter(x,y,label='readings')
plt.plot(a,b,color='red',label='y=x line')
plt.xlabel('DMM(V)')
plt.ylabel('ESP(V)')
plt.title('Before Calibration')
plt.legend()

plt.subplot(1,3,3)

def model_func(x, a, b, c):
    return a * np.exp(b * x) + c


data = pd.read_csv('esp32.csv')
multimeter_readings = data['dmm'].values
adc_voltages = data['esp'].values

x_data = np.array(multimeter_readings)
y_data = np.array(adc_voltages)


popt, pcov = curve_fit(model_func, x_data, y_data)


a_opt, b_opt, c_opt = popt


y_fit = model_func(x_data, *popt)

print("a",a_opt)
print("b",b_opt)
print("c",c_opt)


# Plot the data and the fitted curve
plt.scatter(x_data, y_data, label='Data')
plt.plot(x_data,y_fit, 'r-', label='Fitted curve')
plt.legend()
plt.xlabel('DMM(V)')
plt.ylabel('ESP(V)')
plt.title('Non-linear Curve Fitting')

plt.subplot(1,3,2)
plt.scatter(c,v,label='readings')
plt.plot(a,b,color='red',label='fitting curve')
plt.legend()
plt.xlabel('DMM(V)')
plt.ylabel('ESP(V)')
plt.title('After Calibration')
plt.show()
