import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('diabetes.csv')
plt.figure(figsize=(8,5))
plt.hist(df['Glucose'], bins=10, color='skyblue', edgecolor='black')
plt.title('Histogram of Glucose Levels (10 bins) (Scholar No. 2311201179)')
plt.xlabel('Glucose')
plt.ylabel('Frequency')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
