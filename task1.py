import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create simulated dataset
data = {
    'User': ['U1', 'U2', 'U3', 'U4', 'U5'],
    'Accuracy (%)': [85, 90, 78, 88, 92],
    'Comfort Level (1-10)': [7, 6, 8, 7, 5]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Step 2: Plot Accuracy vs Comfort
plt.figure()
plt.scatter(df['Accuracy (%)'], df['Comfort Level (1-10)'])

# Labels
plt.xlabel('Accuracy (%)')
plt.ylabel('Comfort Level')
plt.title('Accuracy vs Comfort in Prosthetic Device')

# Show labels for each point
for i in range(len(df)):
    plt.text(df['Accuracy (%)'][i], df['Comfort Level (1-10)'][i], df['User'][i])

plt.show()