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
