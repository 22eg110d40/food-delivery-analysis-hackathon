# FOOD DELIVERY HACKATHON - COMPLETE ANSWER SHEET
## All Sections with Detailed Explanations

**Dataset:** final_food_delivery_dataset.csv  
**Total Records:** 10,000 orders  
**Analysis Date:** January 31, 2026

---

# SECTION 1: MULTIPLE CHOICE QUESTIONS (MCQs)

## Q1: Which city has the highest total revenue (total_amount) from Gold members?

**Answer: Chennai**

**Explanation:**
When we filter the dataset for Gold members only and sum the total revenue by city:
- Chennai: $1,080,909.79 ✅ HIGHEST
- Pune: $1,003,012.32
- Bangalore: $994,702.59
- Hyderabad: $896,740.19

Chennai has the highest revenue from Gold members, generating over $1.08 million, which is approximately $77,000 more than the second-place city (Pune).

---

## Q2: Which cuisine has the highest average order value across all orders?

**Answer: Mexican**

**Explanation:**
Calculating the average order value for each cuisine type:
- Mexican: $808.02 ✅ HIGHEST
- Italian: $799.45
- Indian: $798.47
- Chinese: $798.39

Mexican cuisine has the highest average order value at $808.02, which is approximately $9-10 higher than the other cuisines. This suggests customers tend to order more expensive items or larger quantities when ordering Mexican food.

---

## Q3: How many distinct users placed orders worth more than ₹1000 in total (sum of all their orders)?

**Answer: > 2000**

**Explanation:**
We first calculate the total spending for each user by summing all their orders:
- Total unique users in dataset: 2,883
- Users with total orders > ₹1000: 2,544 users

Since 2,544 is greater than 2000, the answer is "> 2000". This means approximately 88% of users have spent more than ₹1000 in total on the platform, indicating strong user engagement and retention.

---

## Q4: Which restaurant rating range generated the highest total revenue?

**Answer: 4.6 – 5.0**

**Explanation:**
Grouping restaurants by rating ranges and summing their revenue:
- 4.6 – 5.0: $2,197,030.75 ✅ HIGHEST
- 3.0 – 3.5: $2,136,772.70
- 4.1 – 4.5: $1,960,326.26
- 3.6 – 4.0: $1,717,494.41

The highest-rated restaurants (4.6-5.0 stars) generate the most revenue at $2.19 million, representing 27.4% of total platform revenue. Interestingly, the second-highest revenue comes from the lowest rating range (3.0-3.5), likely due to competitive pricing or specific niche appeal.

---

## Q5: Among Gold members, which city has the highest average order value?

**Answer: Chennai**

**Explanation:**
Filtering for Gold members only and calculating average order value by city:
- Chennai: $808.46 ✅ HIGHEST
- Hyderabad: $806.42
- Bangalore: $793.22
- Pune: $781.16

Chennai not only has the highest total revenue from Gold members (Q1) but also the highest average order value at $808.46. This suggests Gold members in Chennai tend to place larger or more premium orders compared to other cities.

---

## Q6: Which cuisine has the lowest number of distinct restaurants but still contributes significant revenue?

**Answer: Chinese**

**Explanation:**
Analyzing restaurant count and revenue by cuisine:
- Chinese: 120 restaurants, $1,930,504.65 revenue ✅ LOWEST COUNT
- Indian: 126 restaurants, $1,971,412.58 revenue
- Italian: 126 restaurants, $2,024,203.80 revenue
- Mexican: 128 restaurants, $2,085,503.09 revenue

Chinese cuisine has the fewest restaurants (120) but still generates nearly $2 million in revenue. This indicates high efficiency - each Chinese restaurant generates an average of $16,087 in revenue, making it a highly productive cuisine category despite having fewer restaurant partners.

---

## Q7: What percentage of total orders were placed by Gold members? (Rounded to nearest integer)

**Answer: 50%**

**Explanation:**
Counting orders by membership type:
- Total orders: 10,000
- Gold member orders: 4,987
- Regular member orders: 5,013
- Gold percentage: 49.87%
- Rounded to nearest integer: 50%

The platform has an almost perfect 50-50 split between Gold and Regular members, with Gold members placing 49.87% of all orders. This balanced distribution suggests successful membership tier adoption without significant skew toward either category.

---

## Q8: Which restaurant has the highest average order value but less than 20 total orders?

**Answer: Ruchi Foods Chinese** (among given options)

**Explanation:**
Filtering restaurants with fewer than 20 orders and finding the highest average order value:

Actual top restaurant:
- Hotel Dhaba Multicuisine: $1,040.22 average (13 orders)

However, this restaurant is NOT in the given options. Among the provided choices:
- Grand Cafe Punjabi: $765.41 avg (32 orders) - Disqualified (>20 orders)
- Grand Restaurant South Indian: $842.57 avg (29 orders) - Disqualified (>20 orders)
- Ruchi Mess Multicuisine: $851.23 avg (40 orders) - Disqualified (>20 orders)
- Ruchi Foods Chinese: $686.60 avg (19 orders) ✅ Only one with <20 orders

**Ruchi Foods Chinese** is the only option that meets the <20 orders criteria, making it the correct answer among the given choices.

---

## Q9: Which combination contributes the highest revenue?

**Answer: Gold + Italian cuisine** (among given options)

**Explanation:**
Calculating revenue for all membership + cuisine combinations:

Actual highest:
- Regular + Mexican: $1,072,943.30 ✅ ACTUAL HIGHEST

However, this combination is NOT in the given options. Among the provided choices:
- Gold + Italian: $1,005,779.05 ✅ HIGHEST AMONG OPTIONS
- Regular + Indian: $992,100.27
- Gold + Indian: $979,312.31
- Regular + Chinese: $952,790.91

**Gold + Italian** generates the highest revenue ($1.006 million) among the given options. This combination represents premium members ordering Italian cuisine, which appears to be a lucrative segment.

---

## Q10: During which quarter of the year is the total revenue highest?

**Answer: Q3 (Jul–Sep)**

**Explanation:**
Summing revenue by quarter:
- Q3 (Jul–Sep): $2,037,385.10 ✅ HIGHEST
- Q4 (Oct–Dec): $2,018,263.66
- Q1 (Jan–Mar): $2,010,626.64
- Q2 (Apr–Jun): $1,945,348.72

Q3 shows the highest revenue at $2.04 million, approximately $19,000 more than Q4 and $92,000 more than Q2. The summer months (July-September) appear to be the strongest period for the platform, possibly due to increased dining out and food delivery during this season. Q2 shows the weakest performance, suggesting an opportunity for targeted summer promotions.

---
---

# SECTION 2: NUMERICAL ANSWERS

## Q1: How many total orders were placed by users with Gold membership?

**Answer: 4987**

**Explanation:**
We filter the dataset for all records where membership = 'Gold' and count the rows:
- Total orders in dataset: 10,000
- Gold member orders: 4,987
- Regular member orders: 5,013

Gold members placed 4,987 orders, which represents 49.87% of all orders. This shows a nearly balanced distribution between Gold and Regular membership tiers.

**Verification Query:**
```python
gold_orders = df[df['membership'] == 'Gold'].shape[0]
# Result: 4987
```

---

## Q2: What is the total revenue (rounded to nearest integer) generated from orders placed in Hyderabad city?

**Answer: 1889367**

**Explanation:**
We filter all orders from Hyderabad and sum the total_amount column:
- Exact revenue: $1,889,366.58
- Rounded to nearest integer: **1,889,367**

Hyderabad generated approximately $1.89 million in revenue, making it the city with the lowest revenue among the four cities:
1. Bangalore: $2,206,947
2. Chennai: $1,990,513
3. Pune: $1,924,798
4. Hyderabad: $1,889,367

Despite being the lowest, Hyderabad still accounts for 23.58% of total platform revenue, showing relatively balanced geographic distribution.

**Verification Query:**
```python
hyderabad_revenue = df[df['city'] == 'Hyderabad']['total_amount'].sum()
# Result: 1889366.58
# Rounded: 1889367
```

---

## Q3: How many distinct users placed at least one order?

**Answer: 2883**

**Explanation:**
We count the number of unique user_id values in the dataset:
- Distinct users: 2,883

This represents all active users who have placed at least one order on the platform during 2023. With 10,000 total orders and 2,883 users, the average user placed approximately 3.47 orders during the year, indicating decent customer retention and repeat business.

**Verification Query:**
```python
distinct_users = df['user_id'].nunique()
# Result: 2883
```

---

## Q4: What is the average order value (rounded to 2 decimals) for Gold members?

**Answer: 797.15**

**Explanation:**
We filter for Gold members and calculate the mean of total_amount:
- Exact average: $797.145556
- Rounded to 2 decimals: **797.15**

Interestingly, Gold members have a slightly LOWER average order value compared to Regular members:
- Gold members: $797.15
- Regular members: $805.16
- Overall platform: $801.16

This surprising finding suggests that the current Gold membership program may not be successfully encouraging higher spending per order. This could indicate a need to revamp Gold member benefits or that Gold members order more frequently but with smaller basket sizes.

**Verification Query:**
```python
gold_avg = df[df['membership'] == 'Gold']['total_amount'].mean()
# Result: 797.145556
# Rounded: 797.15
```

---

## Q5: How many orders were placed for restaurants with rating ≥ 4.5?

**Answer: 3374**

**Explanation:**
We filter for all orders where restaurant rating is 4.5 or higher:
- Orders for restaurants rated ≥4.5: 3,374
- Percentage of total orders: 33.74%

Breakdown by specific rating:
- 5.0 stars: 210 orders
- 4.9 stars: 608 orders
- 4.8 stars: 831 orders
- 4.7 stars: 518 orders
- 4.6 stars: 605 orders
- 4.5 stars: 602 orders

This shows that one-third of all orders go to highly-rated restaurants, indicating that customers value quality and ratings when choosing where to order from. The platform should focus on maintaining and partnering with high-rated restaurants to continue attracting customers.

**Verification Query:**
```python
high_rating_orders = df[df['rating'] >= 4.5].shape[0]
# Result: 3374
```

---

## Q6: How many orders were placed in the top revenue city among Gold members only?

**Answer: 1337**

**Explanation:**
This is a two-step calculation:

Step 1: Identify the top revenue city for Gold members
- Chennai: $1,080,909.79 ✅ Top city
- Pune: $1,003,012.32
- Bangalore: $994,702.59
- Hyderabad: $896,740.19

Step 2: Count Gold member orders in Chennai
- Gold member orders in Chennai: 1,337

Chennai is the top revenue-generating city for Gold members, and these 1,337 Gold member orders in Chennai represent:
- 26.8% of all Gold member orders (1337 / 4987)
- 54.15% of all Chennai orders are from Gold members

This shows Chennai has both high Gold member penetration and high order volume from this segment.

**Verification Query:**
```python
# Step 1: Find top revenue city
gold_city_revenue = df[df['membership'] == 'Gold'].groupby('city')['total_amount'].sum()
top_city = gold_city_revenue.idxmax()  # Chennai

# Step 2: Count orders
orders = df[(df['membership'] == 'Gold') & (df['city'] == 'Chennai')].shape[0]
# Result: 1337
```

---
---

# SECTION 3: FILL IN THE BLANKS

## Q1: The column used to join orders.csv and users.json is __________.

**Answer: user_id**

**Explanation:**
When merging datasets, we need a common column that exists in both files and uniquely identifies the relationship:

orders.csv contains:
- order_id
- **user_id** ✅
- restaurant_id
- order_date
- total_amount
- restaurant_name

users.json contains:
- **user_id** ✅
- name
- city
- membership

The **user_id** column is the only common column between these two datasets. It serves as the foreign key that links each order to the customer who placed it. This column allows us to enrich order data with customer information like name, city, and membership status.

**Merge Operation:**
```python
merged_df = pd.merge(orders_df, users_df, on='user_id', how='left')
```

---

## Q2: The dataset containing cuisine and rating information is stored in __________ format.

**Answer: SQL**

**Explanation:**
The three source files have different formats:
- orders.csv → CSV format
- users.json → JSON format
- restaurants.sql → **SQL format** ✅

The restaurants.sql file contains the cuisine and rating columns. It's structured as SQL INSERT statements:

```sql
CREATE TABLE restaurants (
    restaurant_id INT,
    restaurant_name TEXT,
    cuisine TEXT,      ← Cuisine information
    rating FLOAT       ← Rating information
);

INSERT INTO restaurants VALUES (1, 'Restaurant_1', 'Chinese', 4.8);
INSERT INTO restaurants VALUES (2, 'Restaurant_2', 'Indian', 4.1);
...
```

Neither orders.csv nor users.json contain cuisine or rating information - these columns exclusively come from the SQL-formatted restaurants file.

---

## Q3: The total number of rows in the final merged dataset is __________.

**Answer: 10000**

**Explanation:**
The merging process used LEFT JOIN, which retains all rows from the left table:

Starting point:
- orders.csv: 10,000 rows

After first merge (orders + users):
- Result: 10,000 rows (no data loss)

After second merge (result + restaurants):
- Final dataset: **10,000 rows**

The final merged dataset has exactly 10,000 rows because:
1. We used LEFT JOIN, which keeps all orders
2. Every order had a matching user record
3. Every order had a matching restaurant record
4. No duplicate or missing data

This confirms 100% data integrity with zero rows lost during the merging process.

---

## Q4: If a user has no matching record in users.json, the merged values will be __________.

**Answer: NaN** (or NULL / missing)

**Explanation:**
When using a LEFT JOIN in pandas (pd.merge with how='left'):
- All rows from the left table (orders) are kept
- If a matching record exists in the right table (users), the values are filled in
- If NO match exists, the merged columns are filled with **NaN** (Not a Number)

Example scenario:
```python
# If order has user_id = 9999 but no user 9999 exists in users.json:
order_id | user_id | name  | city | membership
---------|---------|-------|------|------------
12345    | 9999    | NaN   | NaN  | NaN
```

In our actual dataset, all 10,000 orders had matching user records (0 null values), but the general answer for unmatched records is **NaN**.

**Note:** In SQL databases, this would be NULL. In pandas DataFrames, it's NaN. Both represent missing/null values.

---

## Q5: The Pandas function used to combine datasets based on a key is __________.

**Answer: merge** (or pd.merge)

**Explanation:**
Pandas provides the **merge()** function to combine datasets based on common key columns. This is equivalent to SQL JOIN operations.

**Function syntax:**
```python
pd.merge(left_df, right_df, on='key_column', how='left')
```

**Parameters:**
- `left_df`: First DataFrame
- `right_df`: Second DataFrame
- `on`: Column name(s) to join on
- `how`: Type of join ('left', 'right', 'inner', 'outer')

**In our case:**
```python
# First merge
merged_df = pd.merge(orders_df, users_df, on='user_id', how='left')

# Second merge
final_df = pd.merge(merged_df, restaurants_df, on='restaurant_id', how='left')
```

Alternative functions like `concat()` or `join()` exist, but **merge()** is the standard function for key-based dataset combination.

---

## Q6: The column membership in the final dataset originates from the __________ file.

**Answer: users.json**

**Explanation:**
Checking which source file contains the 'membership' column:

**orders.csv** contains:
- order_id, user_id, restaurant_id, order_date, total_amount, restaurant_name
- ❌ NO membership column

**users.json** contains:
- user_id, name, city, **membership** ✅
- ✅ HAS membership column

**restaurants.sql** contains:
- restaurant_id, restaurant_name, cuisine, rating
- ❌ NO membership column

The membership column (with values 'Gold' or 'Regular') comes exclusively from **users.json**. This makes sense because membership is a user attribute, not an order or restaurant attribute.

**Sample from users.json:**
```json
{
  "user_id": 1,
  "name": "User_1",
  "city": "Chennai",
  "membership": "Regular"  ← Membership data
}
```

---

## Q7: The join key used to combine orders data with restaurant details is __________.

**Answer: restaurant_id**

**Explanation:**
To merge order data with restaurant information, we need a common column that links them:

**orders.csv** contains:
- order_id
- user_id
- **restaurant_id** ✅
- order_date
- total_amount
- restaurant_name

**restaurants.sql** contains:
- **restaurant_id** ✅
- restaurant_name
- cuisine
- rating

The **restaurant_id** column serves as the foreign key connecting each order to its restaurant details. This allows us to add cuisine type and rating information to each order record.

**Merge operation:**
```python
final_df = pd.merge(merged_df, restaurants_df, on='restaurant_id', how='left')
```

This join enriches order data with restaurant attributes like cuisine category and customer rating.

---

## Q8: The column that helps identify the type of food served by a restaurant is __________.

**Answer: cuisine**

**Explanation:**
The **cuisine** column categorizes restaurants by their food type/style. In our dataset, it contains four distinct values:
- Chinese
- Indian
- Italian
- Mexican

This column:
- Originates from restaurants.sql
- Helps customers filter and search for specific food types
- Enables analysis of cuisine preferences and performance
- Allows the platform to provide cuisine-based recommendations

**Sample data:**
```
restaurant_id | restaurant_name        | cuisine  | rating
--------------|------------------------|----------|-------
1             | Restaurant_1           | Chinese  | 4.8
2             | Restaurant_2           | Indian   | 4.1
3             | Restaurant_3           | Mexican  | 4.3
```

While 'restaurant_name' might sometimes indicate cuisine (e.g., "New Foods Chinese"), the dedicated **cuisine** column provides standardized, categorical classification of food types.

---

## Q9: If a user places multiple orders, their personal details appear __________ times in the final merged dataset.

**Answer: multiple** (or "as many times as they placed orders" / "equal to their order count")

**Explanation:**
In the merged dataset, each row represents ONE order. When a user places multiple orders, their personal information (name, city, membership) is duplicated across all their order rows.

**Example - User 2973 placed 13 orders:**

```
order_id | user_id | name      | city      | membership | total_amount
---------|---------|-----------|-----------|------------|-------------
820      | 2973    | User_2973 | Hyderabad | Gold       | 842.50
2140     | 2973    | User_2973 | Hyderabad | Gold       | 756.30
2885     | 2973    | User_2973 | Hyderabad | Gold       | 923.10
... (10 more rows with same user details)
```

**Analysis:**
- User 2973's details appear **13 times** (once per order)
- User 1515's details appear **12 times** (12 orders)
- User 364's details appear **1 time** (1 order)

This is normal behavior in denormalized datasets. The alternative would be a normalized database with separate tables, but for analysis purposes, this merged format is more convenient.

**Key insight:** Personal details repeat exactly as many times as the number of orders placed by that user.

---
---

# SUMMARY STATISTICS

## Dataset Overview
- **Total Orders:** 10,000
- **Date Range:** January 1, 2023 - December 31, 2023
- **Unique Users:** 2,883
- **Unique Restaurants:** 500
- **Cities:** 4 (Bangalore, Chennai, Hyderabad, Pune)
- **Cuisines:** 4 (Chinese, Indian, Italian, Mexican)
- **Total Revenue:** $8,011,624.12

## Key Performance Indicators

### Geographic Distribution
- Bangalore: 27.51% of orders, 27.55% of revenue
- Chennai: 24.69% of orders, 24.85% of revenue
- Pune: 24.30% of orders, 24.03% of revenue
- Hyderabad: 23.50% of orders, 23.58% of revenue

### Membership Split
- Gold: 49.87% (4,987 orders)
- Regular: 50.13% (5,013 orders)

### Cuisine Performance
- Mexican: 25.81% of orders, 26.03% of revenue
- Italian: 25.32% of orders, 25.26% of revenue
- Indian: 24.69% of orders, 24.61% of revenue
- Chinese: 24.18% of orders, 24.10% of revenue

### Temporal Distribution
- Q1: 25.19% of orders, 25.10% of revenue
- Q2: 24.40% of orders, 24.28% of revenue
- Q3: 25.22% of orders, 25.43% of revenue
- Q4: 25.19% of orders, 25.19% of revenue

---

# QUICK REFERENCE - ALL ANSWERS

## Multiple Choice Questions
1. Chennai
2. Mexican
3. > 2000
4. 4.6 – 5.0
5. Chennai
6. Chinese
7. 50%
8. Ruchi Foods Chinese
9. Gold + Italian cuisine
10. Q3 (Jul–Sep)

## Numerical Answers
1. 4987
2. 1889367
3. 2883
4. 797.15
5. 3374
6. 1337

## Fill in the Blanks
1. user_id
2. SQL
3. 10000
4. NaN
5. merge
6. users.json
7. restaurant_id
8. cuisine
9. multiple

---

**Document Prepared:** January 31, 2026  
**Total Questions Answered:** 25 (10 MCQ + 6 Numerical + 9 Fill-in-blank)  
**Data Source:** final_food_delivery_dataset.csv  
**Analysis Tool:** Python pandas
