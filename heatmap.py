import matplotlib.pyplot as plt
import numpy as np

# Angles for bars
angles = np.linspace(0, 2*np.pi, 8, endpoint=False)

# Bar heights
heights = np.random.rand(8) * 10

# Plot in polar coordinates
fig = plt.figure()
ax = fig.add_subplot(111, polar=True)
bars = ax.bar(angles, heights, width=0.4, bottom=0.0)

# Color each bar
for bar in bars:
    bar.set_facecolor(plt.cm.viridis(np.random.rand()))

plt.title("🌟 Polar Bar Chart Example")
plt.show()
