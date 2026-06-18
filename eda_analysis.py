import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv('books_data.csv')

print("=== EDA ANALYSIS ===\n")
print("Shape:", df.shape)
print("\nBasic Statistics:")
print(df.describe())

# Price Range Analysis
print("\nPrice Range:")
print(f"  Cheap  (under £20)   : {len(df[df['Price (£)'] < 20])} books")
print(f"  Mid    (£20 - £40)   : {len(df[(df['Price (£)'] >= 20) & (df['Price (£)'] < 40)])} books")
print(f"  Expensive (above £40): {len(df[df['Price (£)'] >= 40])} books")

# Rating Analysis
print("\nRating Analysis:")
print(f"  High rated (4-5 stars): {len(df[df['Rating'] >= 4])} books")
print(f"  Low rated  (1-2 stars): {len(df[df['Rating'] <= 2])} books")

# Avg price per rating
print("\nAverage Price per Rating:")
print(df.groupby('Rating')['Price (£)'].mean().round(2))

# Charts
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

price_labels = ['Cheap\n(under £20)', 'Mid\n(£20-£40)', 'Expensive\n(above £40)']
price_counts = [26, 34, 40]
axes[0,0].bar(price_labels, price_counts, color=['green', 'orange', 'red'])
axes[0,0].set_title('Books by Price Range')
axes[0,0].set_ylabel('Number of Books')

avg_price = df.groupby('Rating')['Price (£)'].mean()
axes[0,1].plot(avg_price.index, avg_price.values, marker='o', color='steelblue', linewidth=2)
axes[0,1].set_title('Average Price per Rating')
axes[0,1].set_xlabel('Rating')
axes[0,1].set_ylabel('Avg Price (£)')

rating_counts = df['Rating'].value_counts().sort_index()
axes[1,0].pie(rating_counts.values, labels=[f'{i} Star' for i in rating_counts.index], autopct='%1.1f%%')
axes[1,0].set_title('Rating Distribution')

axes[1,1].scatter(df['Rating'], df['Price (£)'], color='coral', alpha=0.6)
axes[1,1].set_title('Price vs Rating')
axes[1,1].set_xlabel('Rating')
axes[1,1].set_ylabel('Price (£)')

plt.suptitle('Books EDA — CodeAlpha Data Analytics Internship', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('eda_analysis.png', dpi=150)
plt.show()
