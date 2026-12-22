
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("books_dataset.csv")

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

# 1. Book Price Distribution
plt.figure(figsize=(9, 5))

plt.hist(df["Price GBP"], bins=20, edgecolor="black")

plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("visualizations/price_distribution.png")
plt.show()


# 2. Book Rating Distribution
rating_counts = df["Rating"].value_counts().sort_index()

plt.figure(figsize=(8, 5))

plt.bar(
    rating_counts.index,
    rating_counts.values,
    edgecolor="black"
)

plt.title("Distribution of Book Ratings")
plt.xlabel("Rating (Stars)")
plt.ylabel("Number of Books")
plt.xticks([1, 2, 3, 4, 5])

plt.tight_layout()
plt.savefig("visualizations/rating_distribution.png")
plt.show()


# 3. Average Price by Rating
average_price = df.groupby("Rating")["Price GBP"].mean()

plt.figure(figsize=(8, 5))

plt.plot(
    average_price.index,
    average_price.values,
    marker="o"
)

plt.title("Average Book Price by Rating")
plt.xlabel("Rating (Stars)")
plt.ylabel("Average Price (£)")
plt.xticks([1, 2, 3, 4, 5])
plt.grid(True)

plt.tight_layout()
plt.savefig("visualizations/average_price_by_rating.png")
plt.show()


print("All visualizations created successfully!")
print("Charts saved inside the visualizations folder.")
