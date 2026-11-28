import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
N = 5000
x = np.random.rand(N)
y = np.random.rand(N)
plt.scatter(x, y)
ax.set_xlabel('x')
ax.set_ylabel('y')
plt.show()