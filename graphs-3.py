#Collection of graphs

# 1- Box Plot
from matplotlib import pyplot as plt
import seaborn as sns
import numpy as np
data = [np.random.normal(0, std, 100) for std in range(1, 4)]
sns.boxplot(data=data)
plt.title("Box Plot of Random Normal Distributions")
plt.xlabel("Category")
plt.ylabel("Values")
plt.show()


# 2- Histogram
import matplotlib.pyplot as plt

data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]
bins = [1, 2, 3, 4, 5, 6] 
plt.hist(data, bins=bins, edgecolor='black', alpha=0.7)

plt.title('Histogram Example')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.yticks([0, 1, 2, 3, 4, 5])
plt.grid(axis='y', alpha=0.75)
plt.show()


# 3- Sine Chart
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)
plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()


# 4 - HeatMap
import matplotlib.pyplot as plt
import numpy as np

angles = np.linspace(0, 2*np.pi, 8, endpoint=False)
heights = np.random.rand(8) * 10
fig = plt.figure()
ax = fig.add_subplot(111, polar=True)
bars = ax.bar(angles, heights, width=0.4, bottom=0.0)
for bar in bars:
    bar.set_facecolor(plt.cm.viridis(np.random.rand()))

plt.title("🌟 Polar Bar Chart Example")
plt.show()


# 5- Radar Chart
import matplotlib.pyplot as plt
import numpy as np

# -------- Categories and Values --------
categories = ['Strength', 'Agility', 'Intelligence', 'Vitality', 'Sense', 'Loyalty', 'Relationship']
values = [80, 60, 70, 90, 50, 70, 35]

# Close the circle by repeating the first value at the end
values += values[:1]

# Calculate angle for each category
angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
angles += angles[:1]

# -------- Create Plot --------
fig, ax = plt.subplots(figsize=(6,6), subplot_kw=dict(polar=True))

# Draw outline
ax.plot(angles, values, linewidth=2, linestyle='solid', color='cyan')
ax.fill(angles, values, color='cyan', alpha=0.3)

# Set category labels
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, color='white', fontsize=10)

# Set radial limits
ax.set_rlabel_position(30)
ax.set_yticks([20,40,60,80,100])
ax.set_yticklabels(["20","40","60","80","100"], color="gray", fontsize=8)
ax.set_ylim(0,100)

# Style background like a game screen
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

plt.title("Your status", color='white', fontsize=15, pad=20)
plt.show()


