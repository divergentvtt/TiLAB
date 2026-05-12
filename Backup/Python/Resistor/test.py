import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Generate random values with up to three decimal places
mean = 0
std_dev = 1
num_samples = 1000
random_values = np.random.normal(mean, std_dev, num_samples)

# Create a histogram
hist, bins, _ = plt.hist(random_values, bins=30, density=True, alpha=0.6, color='blue', label='Histogram')

# Overlay a normal distribution curve
x_range = np.linspace(min(bins), max(bins), 100)
normal_curve = norm.pdf(x_range, mean, std_dev)
scaling_factor = max(hist) / max(normal_curve) * 0.8
plt.plot(x_range, normal_curve * scaling_factor, color='red', label='Scaled Normal Distribution')

# Adjust x-axis labels to show up to three decimal places
plt.xticks(np.around(bins, decimals=3))

plt.xlabel('Value')
plt.ylabel('Probability Density')
plt.title('Histogram with Scaled X-Axis Labels')
plt.legend()

plt.show()
