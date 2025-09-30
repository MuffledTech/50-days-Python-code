# Learning SciPy for Beginners
import numpy as np
from scipy import integrate, optimize, linalg, stats, signal
import matplotlib.pyplot as plt

print("\n=== Welcome to SciPy Learning ===")

# 1. Integration Example: integrate sin(x) from 0 to pi
result, error = integrate.quad(np.sin, 0, np.pi)
print("\n1. Integration of sin(x) from 0 to pi:")
print("Result =", result, " | Error =", error)

# 2. Solving Equations Example: Solve x^2 - 4 = 0
def equation(x):
    return x**2 - 4

root = optimize.fsolve(equation, x0=2)  # initial guess = 2
print("\n2. Root of equation x^2 - 4 = 0:")
print("Root =", root)

# 3. Linear Algebra Example: Solve Ax = b
A = np.array([[3, 1], [1, 2]])
b = np.array([9, 8])
x = linalg.solve(A, b)
print("\n3. Solving Linear Algebra (Ax = b):")
print("Solution x =", x)

# 4. Statistics Example: Normal Distribution
mean, std_dev = 0, 1  # Standard normal distribution
values = np.linspace(-3, 3, 100)
pdf = stats.norm.pdf(values, mean, std_dev)

print("\n4. Statistics: Normal Distribution PDF at x=0:", stats.norm.pdf(0, mean, std_dev))

# Plot normal distribution
plt.plot(values, pdf, label="Normal Distribution PDF")
plt.title("Normal Distribution (mean=0, std=1)")
plt.legend()
plt.show()

# 5. Signal Processing Example: Create & filter a signal
t = np.linspace(0, 1, 500, endpoint=False)
signal_data = np.sin(2*np.pi*30*t) + np.sin(2*np.pi*60*t)
# Apply low-pass filter
b, a = signal.butter(3, 0.2)
filtered_signal = signal.filtfilt(b, a, signal_data)

print("\n5. Signal Processing: Created a noisy signal and applied a filter")

# Plot original vs filtered signal
plt.figure()
plt.plot(t, signal_data, label="Original Signal")
plt.plot(t, filtered_signal, label="Filtered Signal", linewidth=2)
plt.legend()
plt.title("Signal Processing with SciPy")
plt.show()
