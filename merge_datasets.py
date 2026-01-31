import pandas as pd
import json
import re

print("="*80)
print("FOOD DELIVERY DATASET MERGER - HACKATHON SOLUTION")
print("="*80)

# Step 1: Load CSV Data (orders.csv)
print("\n📊 Step 1: Loading CSV Data (orders.csv)")
print("-" * 80)
orders_df = pd.read_csv('/mnt/user-data/uploads/orders.csv')
print(f"✓ Loaded {len(orders_df)} orders")
print(f"✓ Columns: {list(orders_df.columns)}")
print("\nFirst 5 rows of orders:")
print(orders_df.head())

# Step 2: Load JSON Data (users.json)
print("\n\n👥 Step 2: Loading JSON Data (users.json)")
print("-" * 80)
with open('/mnt/user-data/uploads/users.json', 'r') as f:
    users_data = json.load(f)
users_df = pd.DataFrame(users_data)
print(f"✓ Loaded {len(users_df)} users")
print(f"✓ Columns: {list(users_df.columns)}")
print("\nFirst 5 rows of users:")
print(users_df.head())

# Step 3: Load SQL Data (restaurants.sql)
print("\n\n🍽️  Step 3: Loading SQL Data (restaurants.sql)")
print("-" * 80)
with open('/mnt/user-data/uploads/restaurants.sql', 'r') as f:
    sql_content = f.read()

# Parse SQL INSERT statements
restaurants_data = []
pattern = r"INSERT INTO restaurants VALUES \((\d+), '([^']+)', '([^']+)', ([\d.]+)\);"
matches = re.findall(pattern, sql_content)

for match in matches:
    restaurants_data.append({
        'restaurant_id': int(match[0]),
        'restaurant_name_sql': match[1],
        'cuisine': match[2],
        'rating': float(match[3])
    })

restaurants_df = pd.DataFrame(restaurants_data)
print(f"✓ Loaded {len(restaurants_df)} restaurants")
print(f"✓ Columns: {list(restaurants_df.columns)}")
print("\nFirst 5 rows of restaurants:")
print(restaurants_df.head())

# Step 4: Merge the Data
print("\n\n🔗 Step 4: Merging the Datasets")
print("-" * 80)

# First merge: orders with users (left join on user_id)
print("Merging orders with users (on user_id)...")
merged_df = pd.merge(orders_df, users_df, on='user_id', how='left')
print(f"✓ After user merge: {len(merged_df)} rows")

# Second merge: result with restaurants (left join on restaurant_id)
print("Merging with restaurants (on restaurant_id)...")
final_df = pd.merge(merged_df, restaurants_df, on='restaurant_id', how='left')
print(f"✓ After restaurant merge: {len(final_df)} rows")

# Step 5: Create Final Dataset
print("\n\n📁 Step 5: Creating Final Dataset")
print("-" * 80)

# Reorder columns for better readability
column_order = [
    'order_id', 'user_id', 'name', 'city', 'membership',
    'restaurant_id', 'restaurant_name', 'cuisine', 'rating',
    'order_date', 'total_amount'
]

final_df = final_df[column_order]

print(f"✓ Final dataset shape: {final_df.shape}")
print(f"✓ Columns in final dataset: {list(final_df.columns)}")

# Check for missing values
print("\n📊 Data Quality Check:")
print("-" * 80)
print("Missing values per column:")
print(final_df.isnull().sum())

print("\n📈 Dataset Statistics:")
print("-" * 80)
print(f"Total Orders: {len(final_df)}")
print(f"Unique Users: {final_df['user_id'].nunique()}")
print(f"Unique Restaurants: {final_df['restaurant_id'].nunique()}")
print(f"Unique Cities: {final_df['city'].nunique()}")
print(f"Cities: {sorted(final_df['city'].unique())}")
print(f"Membership Types: {sorted(final_df['membership'].unique())}")
print(f"Cuisines: {sorted(final_df['cuisine'].unique())}")
print(f"Date Range: {final_df['order_date'].min()} to {final_df['order_date'].max()}")
print(f"Total Revenue: ${final_df['total_amount'].sum():,.2f}")

# Save to CSV
output_path = '/mnt/user-data/outputs/final_food_delivery_dataset.csv'
final_df.to_csv(output_path, index=False)
print(f"\n✅ SUCCESS! Final dataset saved to: {output_path}")

print("\n" + "="*80)
print("DATASET MERGER COMPLETE!")
print("="*80)
print("\nFirst 10 rows of final dataset:")
print(final_df.head(10))

print("\n📌 KEY INSIGHTS FOR ANALYSIS:")
print("-" * 80)
print("Students should analyze:")
print("1. Order trends over time (by month/season)")
print("2. User behavior patterns (frequency, spending)")
print("3. City-wise performance (revenue, orders)")
print("4. Cuisine-wise performance (popularity, revenue)")
print("5. Membership impact (Gold vs Regular)")
print("6. Revenue distribution and seasonality")
print("7. Restaurant ratings impact on orders")
