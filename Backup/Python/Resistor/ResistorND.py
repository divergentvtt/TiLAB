import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Generate random values from a normal distribution
mean = 0
std_dev = 1
num_samples = 1000
random_values = np.random.normal(mean, std_dev, num_samples)

# Create a histogram
plt.hist(random_values, bins=30, density=True, alpha=0.6, color='blue', label='Histogram')

# Overlay a normal distribution curve
x_range = np.linspace(min(random_values), max(random_values), 100)
normal_curve = norm.pdf(x_range, mean, std_dev)
plt.plot(x_range, normal_curve, color='red', label='Normal Distribution')

# Adjust the scaling of the normal distribution curve
hist, _ = np.histogram(random_values, bins=30, density=True)
scaling_factor = max(hist) / max(normal_curve) * 1  # Adjust the scaling factor as needed
plt.plot(x_range, normal_curve * scaling_factor, color='red', linestyle='dashed', label='Scaled Normal Distribution')

plt.xlabel('Value')
plt.ylabel('Probability Density')
plt.title('Histogram with Normal Distribution Overlay')
plt.legend()

plt.show()
