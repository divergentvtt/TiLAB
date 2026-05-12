import matplotlib.pyplot as plt 
import numpy as np
from scipy.optimize import curve_fit
import pandas as pd

data1= pd.read_csv('y=x(mv).csv')
x=data1['x'].values
y=data1['y'].values

data3 = pd.read_csv('NanoCalib.csv')
p=data3['dmm'].values
q=data3['nano'].values

data2=pd.read_csv('NanoAfterCal.csv')
r=data2['dmm'].values
t=data2['nano'].values


plt.subplot(1,3,1)
plt.xlabel("DMM(V)")
plt.ylabel("Nano(V)")
plt.title("Before Calibration")
plt.scatter(p,q,label='readings')
plt.plot(x,y,color='red')
plt.legend()




plt.subplot(1,3,2)
plt.xlabel("DMM(V)")
plt.ylabel("Nano(V)")
plt.title("After Calibration")
plt.scatter(r,t,label='reading')
plt.plot(x,y,color='red')
plt.legend()


def model_func(x, a, b, c):
    return a * np.exp(b * x) + c


data = pd.read_csv('NanoCalib.csv')
multimeter_readings = data['dmm'].values
adc_voltages = data['nano'].values

x_data = np.array(multimeter_readings)
y_data = np.array(adc_voltages)


popt, pcov = curve_fit(model_func, x_data, y_data,maxfev=5500)


a_opt, b_opt, c_opt = popt


y_fit = model_func(x_data, *popt)

print("a",a_opt)
print("b",b_opt)
print("c",c_opt)


# Plot the data and the fitted curve
plt.subplot(1,3,3)
plt.scatter(x_data, y_data, label='Data')
plt.plot(x_data,y_fit, 'r-', label='Fitted curve')
plt.legend()
plt.xlabel('DMM(V)')
plt.ylabel('Nano(V)')
plt.title('Non-linear Curve Fitting')
plt.show()