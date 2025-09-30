import matplotlib.pyplot as plt

fruits = ['Apples', 'Bananas', 'Cherries', 'Dates', 'Elderberries']
quantities = [10, 24, 36, 18, 5]
plt.bar(fruits, quantities, color='skyblue', edgecolor='black')
plt.xlabel('Fruits')
plt.ylabel('Quantities')
plt.title('Fruit Quantities')
plt.show()