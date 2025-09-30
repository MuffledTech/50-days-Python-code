import matplotlib.pyplot as plt
import numpy as np

# Generate x values
x = np.linspace(0, 2 * np.pi, 100)
# Compute y values (sine of x)
y = np.sin(x)

# Plot the sine wave
plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()
