import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np

# Assuming a mean of 0 and standard deviation of 1
mean = 0
std_dev = 1

# Generate data points
x = np.linspace(-3 * std_dev + mean, 3 * std_dev + mean, 1000)
y = norm.pdf(x, mean, std_dev)

# Define areas and colors (matching the image)
areas = [
    (-1 * std_dev + mean, 1 * std_dev + mean),  # -1 SD to 1 SD
    (-2 * std_dev + mean, -1 * std_dev + mean),  # -2 SD to -1 SD
    (1 * std_dev + mean, 2 * std_dev + mean),  # 1 SD to 2 SD
    (-3 * std_dev + mean, -2 * std_dev + mean),  # -3 SD to -2 SD
    (2 * std_dev + mean, 3 * std_dev + mean)  # 2 SD to 3 SD
]
colors = ['#d3d3d3', '#a9a9a9', '#a9a9a9', '#696969', '#696969']  # Matching the light to dark gray color scheme
labels = ["-1 SD to 1 SD", "-2 SD to -1 SD", "1 SD to 2 SD", "-3 SD to -2 SD", "2 SD to 3 SD"]

# Plot the normal distribution
plt.plot(x, y, 'k', linewidth=2)

# Fill areas under the curve and create the legend
for (start, end), color, label in zip(areas, colors, labels):
    plt.fill_between(x, y, where=(x >= start) & (x <= end), color=color, alpha=0.5, label=label)

# Custom x-axis labels
sigma_labels = ['-3', '-2', '-1', '0', '1', '2', '3']
plt.xticks(ticks=np.arange(-3, 4, 1), labels=sigma_labels)

plt.xlabel("multiple of $\sigma$")
plt.ylabel("Probability Density")
plt.title("Normal Distribution with Shaded Standard Deviations")
plt.legend(title="Percentage within range")

plt.show()
