import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("housing.csv")

plt.figure(figsize=(8,5))
sns.histplot(df["Price"], kde=True, bins=10)
plt.title("Distribution of House Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

skewness = df["Price"].skew()
kurt = df["Price"].kurt()

print("Skewness of Price:", skewness)
print("Kurtosis of Price:", kurt)

plt.figure(figsize=(8,5))
sns.countplot(x="City", data=df, order=df["City"].value_counts().index)
plt.title("Count of Houses by City")
plt.xticks(rotation=45)
plt.show()

df["Log_Price"] = np.log1p(df["Price"])

plt.figure(figsize=(8,5))
sns.histplot(df["Log_Price"], kde=True, bins=10)
plt.title("Log-Transformed Price Distribution")
plt.xlabel("Log Price")
plt.ylabel("Frequency")
plt.show()

print("Skewness after Log Transform:", df["Log_Price"].skew())
print("Kurtosis after Log Transform:", df["Log_Price"].kurt())
