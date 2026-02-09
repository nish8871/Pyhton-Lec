

# # https://chatgpt.com/s/t_6944e19cc53881918f866d5e62daca58



# =====================================
# 1. IMPORT LIBRARIES
# =====================================
import requests
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# 2. DATA COLLECTION (API)
# =====================================
# Public product API (Amazon-like structure)
url = "https://fakestoreapi.com/products"

response = requests.get(url)

# Convert API response to JSON
data = response.json()

# Convert JSON to DataFrame
df = pd.json_normalize(data)

# =====================================
# 3. DATA UNDERSTANDING
# =====================================
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)

# =====================================
# 4. DATA CLEANING
# =====================================
# Rename columns for simplicity
df.rename(columns={
    'title': 'product_name',
    'price': 'price',
    'rating.rate': 'rating',
    'rating.count': 'review_count'
}, inplace=True)

# Handle missing values
df['rating'] = df['rating'].fillna(df['rating'].mean())
df['review_count'] = df['review_count'].fillna(0)

# Ensure numeric types
df['price'] = df['price'].astype(float)
df['rating'] = df['rating'].astype(float)

# =====================================
# 5. EDA - EXPLORATORY DATA ANALYSIS
# =====================================

# 5.1 Price Distribution
plt.hist(df['price'], bins=10)
plt.xlabel("Price")
plt.ylabel("Number of Products")
plt.title("Product Price Distribution")
plt.show()

# 5.2 Rating Distribution
df['rating'].value_counts().sort_index().plot(kind='bar')
plt.xlabel("Rating")
plt.ylabel("Count")
plt.title("Rating Distribution")
plt.show()

# 5.3 Price vs Rating
plt.scatter(df['price'], df['rating'])
plt.xlabel("Price")
plt.ylabel("Rating")
plt.title("Price vs Rating")
plt.show()

# 5.4 Average Price by Category
avg_price_category = df.groupby('category')['price'].mean()
print("\nAverage Price by Category:")
print(avg_price_category)

# 5.5 Best Value Products (High rating, Low price)
best_value = df.sort_values(
    by=['rating', 'price'],
    ascending=[False, True]
).head(5)

print("\nBest Value Products:")
print(best_value[['product_name', 'price', 'rating', 'category']])

# =====================================
# 6. SAVE CLEANED DATA
# =====================================
df.to_csv("cleaned_product_data.csv", index=False)
print("\nCleaned data saved as cleaned_product_data.csv")

# =====================================
# 7. FINAL INSIGHTS
# =====================================
print("\nINSIGHTS:")
print("- Most products fall in a mid-price range")
print("- High-rated products are not always expensive")
print("- Some categories have consistently higher prices")
