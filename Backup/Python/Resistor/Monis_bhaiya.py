import numpy as np
import matplotlib.pyplot as plt

# Function to generate random data
def generate_data():
    x = np.linspace(0, 10, 100)  # Generate 100 data points from 0 to 10
    y = np.random.rand(100)      # Generate random y values
    return x, y

# Function to update the plot
def update_plot(x, y, line):
    new_x, new_y = generate_data()
    line.set_xdata(np.append(line.get_xdata(), new_x))
    line.set_ydata(np.append(line.get_ydata(), new_y))
    ax.relim()              # Recompute the data limits
    ax.autoscale_view()     # Autoscale the axes
    plt.draw()              # Redraw the plot

# Set up the figure and axis
fig, ax = plt.subplots()
line, = ax.plot([], [], 'b-')  # Create an empty line for the plot

# Set up the plot properties
ax.set_xlim(0, 10)
ax.set_ylim(0, 1)
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_title('Live Plot')

# Update the plot every 0.1 seconds
plt.ion()  # Turn on interactive mode
plt.show()

# Continuously update the plot
while True:
    update_plot(ax.get_lines()[0].get_xdata(), ax.get_lines()[0].get_ydata(), line)
    plt.pause(2)  # Pause for a short interval before updating again
