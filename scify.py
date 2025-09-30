import numpy as np
from scipy import stats, signal
import matplotlib.pyplot as plt

# 1. Normal Distribution (Statistics)
x = np.linspace(-3, 3, 100)
y = stats.norm.pdf(x, 0, 1)  # mean=0, std=1
plt.plot(x, y, label="Normal Distribution")
plt.title("Normal Distribution (mean=0, std=1)")
plt.legend()
plt.show()

# 2. Signal Processing Example
t = np.linspace(0, 1, 500, endpoint=False)
sig = np.sin(2*np.pi*30*t) + np.sin(2*np.pi*60*t)
b, a = signal.butter(3, 0.2)
filtered = signal.filtfilt(b, a, sig)

plt.plot(t, sig, label="Original")
plt.plot(t, filtered, label="Filtered", linewidth=2)
plt.title("Signal Filtering with SciPy")
plt.legend()
plt.show()
