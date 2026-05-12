import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import shapiro

# Load data from CSV file
file_path = 'MS1.csv'  # Replace with your actual file path
data = pd.read_csv(file_path)

# Assuming the data is in a column named 'values'
values = data['reading']

# Calculate statistics
mean = np.mean(values)
median = np.median(values)
variance = np.var(values, ddof=1)
std_dev = np.std(values, ddof=1)

# Perform Shapiro-Wilk test for normality
shapiro_stat, shapiro_p_value = shapiro(values)

# Plot histogram
plt.figure(figsize=(100, 60))
plt.hist(values, bins=100, alpha=0.7, color='blue', edgecolor='black')#1k - 27 , 10k- 30 ,47k- 27, 100k- 27
plt.title('Mustard Seeds')
plt.xlabel('Diameter(mm)')
plt.ylabel('Frequency')

# Display statistics on the plot
textstr = '\n'.join((
    f'Mean: {mean:.2f}''mm',
    f'Median: {median:.2f}''mm',
    f'Variance: {variance:.2f}',
    f'Std Dev: {std_dev:.2f}'))
    

# Print text box on the plot
props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
plt.text(0.75, 0.95, textstr, transform=plt.gca().transAxes, fontsize=10,
         verticalalignment='top', bbox=props)

plt.show()
