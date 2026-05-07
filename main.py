import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Data/books.csv")

print("===== First 5 Rows =====")
print(df.head())

print("\n===== Dataset Info =====")
print(df.info())

print("\n===== Summary Statistics =====")
print(df.describe())

# Check missing values
print("\n===== Missing Values =====")
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

print("\n===== Cleaning Done =====")
print("Total Rows:", len(df))

# Create final price after discount bangla
df["final_bangla_price"] = df["bangla_price"] - (
    df["bangla_price"] * df["discount_percent"] / 100
)

print("\n===== Final Price Added Bangla =====")
print(df[["book_name", "final_bangla_price"]])

# Create final price after discount english
df["final_english_price"] = df["english_price"] - (
    df["english_price"] * df["discount_percent"] / 100
)

print("\n===== Final Price Added English =====")
print(df[["book_name", "final_english_price"]])


# Most expensive book
most_expensive = df.loc[df["bangla_price"].idxmax()]

print("\n===== Most Expensive Book =====")
print(most_expensive["book_name"])

# Cheapest book
cheapest = df.loc[df["bangla_price"].idxmin()]

print("\n===== Cheapest Book =====")
print(cheapest["book_name"])

# Average price
average_price = df["bangla_price"].mean()

print("\n===== Average Bangla Price =====")
print(round(average_price, 2))

# -----------------------------
# Chart 1 - Bar Chart
# -----------------------------

plt.figure(figsize=(12,7))

plt.bar(df["book_name"], df["bangla_price"])

plt.xticks(rotation=45)

plt.xlabel("Book Name")
plt.ylabel("Bangla Price")
plt.title("Bangla Book Price Analysis")

plt.tight_layout()

plt.savefig("Output/chart1_book_price.png")

plt.show()

# -----------------------------
# Chart 2 - Bar Chart english price
# -----------------------------

plt.figure(figsize=(12,7))

plt.bar(df["book_name"], df["english_price"])

plt.xticks(rotation=45)

plt.xlabel("Book Name")
plt.ylabel("English Price")
plt.title("English Book Price Analysis")

plt.tight_layout()

plt.savefig("Output/chart2_english_price.png")

plt.show()
# -----------------------------
# Chart 3 - Bangla vs English Price Comparison
# -----------------------------

plt.figure(figsize=(10,5))

plt.plot(
    df["book_name"],
    df["bangla_price"],
    marker="o",
    label="Bangla Price"
)

plt.plot(
    df["book_name"],
    df["english_price"],
    marker="o",
    label="English Price"
)

plt.xlabel("Book Name")
plt.ylabel("Price")
plt.title("Bangla Price vs English Price")

plt.xticks(rotation=45)

plt.legend()

plt.tight_layout()

plt.savefig("Output/chart3_price_comparison.png")

plt.show()

# -----------------------------
# Chart 4 - Scatter Plot
# -----------------------------

plt.figure(figsize=(10,5))

plt.scatter(
    df["discount_percent"],
    df["bangla_price"]
)

plt.xlabel("Discount Percent")
plt.ylabel("Bangla Price")

plt.title("Bangla Price vs Discount")

plt.tight_layout()

plt.savefig("Output/chart4_discount.png")

plt.show()

# -----------------------------
# Chart 5 - Heatmap
# -----------------------------

plt.figure(figsize=(8,5))

sns.heatmap(
    df[
        [
            "total_versions",
            "bangla_price",
            "english_price",
            "discount_percent"
        ]
    ].corr(),
    annot=True
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("Output/chart5_heatmap.png")

plt.show()

print("\n===== All Charts Saved =====")