import matplotlib.pyplot as plt
import numpy as np

# The x and y values for the sine function
x = np.linspace(0, 6, 500) * np.pi
y = np.sin(x)

# Create a figure
fig, axs = plt.subplots(figsize=(5, 4))

# Plot the sine line 
axs.plot(x, y)

# Set the major ticks to the multiples of pi: 0, pi, 2pi, 3pi, 4pi, 5pi, 6pi
major_ticks = np.arange(0, 6.1, 1) * np.pi
# Use 0, pi, 2pi, ..., 6pi as tick labels
major_labels = ['0', ''] + [f'' for i in [2, 3, 4, 5, 6]]

# Set the minor ticks to 0, pi/4, pi/2, ...
minor_ticks = np.arange(0, 6.1, 0.5) * np.pi
# Use empty labels
minor_labels = np.repeat('', len(minor_ticks))

# Set the major and minor ticks on the x axis
axs.set_xticks(major_ticks, labels=major_labels, minor=False)
axs.set_xticks(minor_ticks, labels=minor_labels, minor=True)