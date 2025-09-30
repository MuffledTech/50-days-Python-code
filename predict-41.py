# Step 1: Import libraries
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Step 2: Prepare data
# Hours studied vs Scores
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)  # input (hours)
y = np.array([10, 20, 30, 40, 50, 60, 70, 80])         # output (score)

# Step 3: Create a model
model = LinearRegression()

# Step 4: Train the model
model.fit(X, y)

# Step 5: Make predictions
hours = np.array([9, 10]).reshape(-1, 1)  # predict for 9 and 10 hours
predicted_scores = model.predict(hours)

print("Predicted Scores:", predicted_scores)

# Step 6: Visualize
plt.scatter(X, y, color='blue')         # original data
plt.plot(X, model.predict(X), color='red') # regression line
plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.title("Linear Regression Example")
plt.show()
