import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("housing_correlation.csv")

correlation_matrix = df.corr()

plt.figure(figsize=(8,6))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Matrix Heatmap")
plt.show()

high_corr_pairs = []

for i in correlation_matrix.columns:
    for j in correlation_matrix.columns:
        if i != j:
            if abs(correlation_matrix.loc[i, j]) > 0.8:
                high_corr_pairs.append((i, j, correlation_matrix.loc[i, j]))

print("Highly Correlated Feature Pairs (>|0.8|):")
for pair in high_corr_pairs:
    print(pair)

plt.figure(figsize=(6,5))
sns.boxplot(y=df["Price"])
plt.title("Boxplot of Price (Outlier Detection)")
plt.show()
