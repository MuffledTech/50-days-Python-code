import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# ---------------- Multiplicative Chart ----------------
# (x vs y = k*x relationship)
x = np.linspace(1, 10, 50)
y = 3 * x  # multiplicative relation

plt.figure(figsize=(6,4))
plt.scatter(x, y, color="red", label="y = 3x")
plt.plot(x, y, color="blue")
plt.title("Multiplicative Chart (y = kx)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()


# ---------------- Violin Chart ----------------
data = np.random.normal(loc=0, scale=1, size=200)

plt.figure(figsize=(6,4))
sns.violinplot(y=data, color="skyblue")
plt.title("Violin Chart")
plt.show()


# ---------------- Donut Chart ----------------
sizes = [20, 30, 25, 25]
labels = ["A", "B", "C", "D"]

fig, ax = plt.subplots(figsize=(6,6))
ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
# Draw circle for donut effect
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig.gca().add_artist(centre_circle)
plt.title("Donut Chart")
plt.show()


# ---------------- Heatmap ----------------
matrix = np.random.rand(6,6)

plt.figure(figsize=(6,4))
sns.heatmap(matrix, annot=True, cmap="coolwarm")
plt.title("Heatmap")
plt.show()


# ---------------- Histogram ----------------
data = np.random.randn(1000)

plt.figure(figsize=(6,4))
plt.hist(data, bins=30, color="green", edgecolor="black")
plt.title("Histogram")
plt.show()


# ---------------- Boxplot ----------------
data = [np.random.normal(0, std, 100) for std in range(1, 4)]

plt.figure(figsize=(6,4))
plt.boxplot(data, vert=True, patch_artist=True)
plt.title("Boxplot")
plt.xticks([1,2,3], ["Group 1", "Group 2", "Group 3"])
plt.show()
