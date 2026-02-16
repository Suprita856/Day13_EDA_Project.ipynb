import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("housing_interaction.csv")

plt.figure(figsize=(8,5))
sns.scatterplot(x="SquareFootage", y="Price", data=df)
plt.title("Square Footage vs Price")
plt.xlabel("Square Footage")
plt.ylabel("Price")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x="City", y="Price", data=df)
plt.title("City vs Price")
plt.xticks(rotation=45)
plt.show()

correlation = df["SquareFootage"].corr(df["Price"])
print("Correlation between SquareFootage and Price:", correlation)
