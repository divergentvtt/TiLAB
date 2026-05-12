import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import shapiro

# List of file paths
file_paths = ['1K.csv', '10K.csv', '47K.csv', '100K.csv']  # Replace with actual file paths

# Initialize lists to store statistics for each file
statistics = []

# Create subplots
fig, axs = plt.subplots(2, 2, figsize=(12, 8))

# Loop through each file
for i, file_path in enumerate(file_paths):
    # Load data from CSV file
    data = pd.read_csv(file_path)
    
    # Assuming the data is in a column named 'values'
    values = data['Val']
    
    # Calculate statistics
    mean = np.mean(values)
    median = np.median(values)
    variance = np.var(values, ddof=1)
    std_dev = np.std(values, ddof=1)
    
    # Perform Shapiro-Wilk test for normality
    shapiro_stat, shapiro_p_value = shapiro(values)
    
    # Append statistics to the list
    statistics.append({'mean': mean, 'median': median, 'variance': variance, 'std_dev': std_dev,
                       'shapiro_stat': shapiro_stat, 'shapiro_p_value': shapiro_p_value})
    
    # Plot histogram
    row = i // 2
    col = i % 2
    axs[row, col].hist(values, bins=30, alpha=0.7, color='blue', edgecolor='black')
    axs[row, col].axvline(mean, color='r', linestyle='dashed', linewidth=1, label=f'Mean: {mean:.2f}')
    axs[row, col].axvline(median, color='g', linestyle='dashed', linewidth=1, label=f'Median: {median:.2f}')
    axs[row, col].set_title(f'Histogram for {file_path}')
    axs[row, col].set_xlabel('Values')
    axs[row, col].set_ylabel('Frequency')
    axs[row, col].legend(loc='upper right')

# Add statistical annotations
for i, file_path in enumerate(file_paths):
    row = i // 2
    col = i % 2
    stats_text = '\n'.join([f'Variance: {statistics[i]["variance"]:.2f}',
                            f'Std Dev: {statistics[i]["std_dev"]:.2f}',
                            f'Shapiro-Wilk Stat: {statistics[i]["shapiro_stat"]:.4f}',
                            f'P-Value: {statistics[i]["shapiro_p_value"]:.4f}'])
    axs[row, col].text(0.1, 0.7, stats_text, transform=axs[row, col].transAxes, fontsize=10, verticalalignment='top')

plt.tight_layout()
plt.show()
