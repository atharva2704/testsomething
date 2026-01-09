import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('diabetes.csv')
plt.figure(figsize=(10,6))
sns.boxplot(data=df, orient='v')
plt.title('Boxplot for All Numerical Attributes (Scholar No. 2311201179)')
plt.xlabel('Attributes')
plt.ylabel('Values')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
