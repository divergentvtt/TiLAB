import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import pandas as pd


def exponential_function(x, a, b):
    return a * np.exp(b * x) 


data = pd.read_csv('LED.csv')
x_data = data['volLed'].values
y_data = data['Curr_LED'].values



params, covariance = curve_fit(exponential_function, x_data, y_data,)


a_optimized, b_optimized = params


y_fitted = exponential_function(x_data, a_optimized, b_optimized)
plt.subplot(1,2,1)
plt.scatter(x_data, y_data, label='Original Data')
plt.plot(x_data, y_fitted, color='red', label='Fitted Exponential Curve')

plt.xlabel('Voltage (V)')
plt.ylabel(' Current (A)')
plt.title('I-V Characteristics')

plt.subplot(1,2,2)
plt.xlabel('Voltage (V)')
plt.ylabel(' Current (A)')
plt.title('I-V Characteristics') 
plt.scatter(x_data,y_data)
plt.plot(x_data,y_data,color='red')
plt.show()


