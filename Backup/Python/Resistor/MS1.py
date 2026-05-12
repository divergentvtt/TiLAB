import matplotlib.pyplot as plt
import pandas as pd 

data=pd.read_csv('MS1.csv')
x=data['reading']
mean = x.mean()
median = x.median()
variance = x.var(ddof=1)
std_dev = x.std(ddof=1)
x=list(x)
bin=[]
a=eval(input("enter step size:"))
m1=min(x)
m2=max(x)
while(m1<m2):
    bin.append(m1)
    m1=m1+a
plt.axis([1,3,0,1000])
plt.hist(x,bins=bin)
plt.title("Distribution of Diameter of mustard seeds")
plt.xlabel("Diameter of mustard seeds in mm")
plt.ylabel("Number of mustard seeds")
plt.text(0.95, 0.95, f'Mean: {mean:.2f}', verticalalignment='top', horizontalalignment='right', transform=plt.gca().transAxes)
plt.text(0.95, 0.90, f'Median: {median:.2f}', verticalalignment='top', horizontalalignment='right', transform=plt.gca().transAxes)
plt.text(0.95, 0.85, f'Variance: {variance:.2f}', verticalalignment='top', horizontalalignment='right', transform=plt.gca().transAxes)
plt.text(0.95, 0.80, f'Standard Deviation: {std_dev:.2f}', verticalalignment='top', horizontalalignment='right', transform=plt.gca().transAxes)


plt.show()