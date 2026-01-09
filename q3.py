import pandas as pd
import matplotlib.pyplot as plt
data = {
    'Failure Category': ['Battery Problem', 'Dust in Plug', 'Gear Oil', 'Brake Oil', 'Central Lock'],
    'Frequency': [1203, 305, 452, 1488, 750]
}
df = pd.DataFrame(data)
df = df.sort_values(by='Frequency', ascending=False)
df['Cumulative %'] = df['Frequency'].cumsum() / df['Frequency'].sum() * 100
fig, ax1 = plt.subplots(figsize=(8,5))
ax1.bar(df['Failure Category'], df['Frequency'], color='lightcoral')
ax1.set_xlabel('Failure Category')
ax1.set_ylabel('Frequency', color='red')
ax2 = ax1.twinx()
ax2.plot(df['Failure Category'], df['Cumulative %'], color='blue', marker='o')
ax2.set_ylabel('Cumulative Percentage', color='blue')
plt.title('Pareto Chart of Car Defects (Scholar No. 2311201179)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
