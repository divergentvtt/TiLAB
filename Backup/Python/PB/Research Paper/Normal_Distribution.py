import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np

mean = 0
std_dev = 1

# Generate data points
x = np.linspace(-3 * std_dev + mean, 3 * std_dev + mean, 1000)
y = norm.pdf(x, mean, std_dev)

# Define areas and colors (light colors)
areas = [
    (-1 * std_dev + mean, 1 * std_dev + mean),  # -1 SD to 1 SD (light blue)
    (-2 * std_dev + mean, -1 * std_dev + mean),  # -2 SD to -1 SD (light red)
    (1 * std_dev + mean, 2 * std_dev + mean),  # 1 SD to 2 SD (light red)
    (-3 * std_dev + mean, -2 * std_dev + mean),  # -3 SD to -2 SD (light green)
    (2 * std_dev + mean, 3 * std_dev + mean)  # 2 SD to 3 SD (light green)
]
colors = ['blue', 'coral', 'coral', 'green', 'green']
labels = ["-1 SD to 1 SD", "-2 SD to -1 SD", "1 SD to 2 SD", "-3 SD to -2 SD", "2 SD to 3 SD"]

# Define cumulative areas
cumulative_areas = [
    (-1 * std_dev + mean, 1 * std_dev + mean),  # -1 SD to 1 SD
    (-2 * std_dev + mean, 2 * std_dev + mean),  # -2 SD to 2 SD
    (-3 * std_dev + mean, 3 * std_dev + mean)  # -3 SD to 3 SD
]
cumulative_labels = ["-1σ to 1σ", "-2σ to 2σ", "-3σ to 3σ"]
cumulative_colors = colors  # Use the same colors as defined earlier

# Calculate the percentages of the cumulative areas
cumulative_percentages = [norm.cdf(high, mean, std_dev) - norm.cdf(low, mean, std_dev) for low, high in cumulative_areas]

# Plot the normal distribution
plt.plot(x, y, label="Normal Distribution")

# Shade the cumulative areas
for i, (low, high) in enumerate(cumulative_areas):
    plt.fill_between(x, y, where=(x >= low) & (x <= high), color=cumulative_colors[i], alpha=0.3,
                     label=f"{cumulative_labels[i]} ({cumulative_percentages[i]*100:.2f}%)")

# Custom x-axis labels
sigma_labels = ['-3σ', '-2σ', '-1σ', '0', '1σ', '2σ', '3σ']
plt.xticks(ticks=np.arange(-3 * std_dev, 4 * std_dev, std_dev), labels=sigma_labels)

plt.xlabel("")
plt.ylabel("Probability Density")
plt.title("Normal Distribution")
plt.legend()

plt.show()
