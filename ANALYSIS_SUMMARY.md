# FOOD DELIVERY DATASET - HACKATHON SOLUTION
## Complete Data Integration & Analysis Report

---

## 📋 EXECUTIVE SUMMARY

This document presents the complete solution for the Food Delivery Hackathon challenge, including:
- ✅ Dataset integration from 3 different sources (CSV, JSON, SQL)
- ✅ Data merging using proper join techniques
- ✅ Comprehensive analysis across 8 key dimensions
- ✅ Actionable insights and recommendations

---

## 🗂️ DATASET INTEGRATION PROCESS

### Step 1: Load CSV Data (orders.csv)
- **Records**: 10,000 orders
- **Fields**: order_id, user_id, restaurant_id, order_date, total_amount, restaurant_name
- **Date Range**: January 1, 2023 - December 31, 2023
- **Total Revenue**: $8,011,624.12

### Step 2: Load JSON Data (users.json)
- **Records**: 3,000 users
- **Fields**: user_id, name, city, membership
- **Cities**: Bangalore, Chennai, Hyderabad, Pune
- **Membership Types**: Gold (49.9%), Regular (50.1%)

### Step 3: Load SQL Data (restaurants.sql)
- **Records**: 500 restaurants
- **Fields**: restaurant_id, restaurant_name, cuisine, rating
- **Cuisines**: Chinese, Indian, Italian, Mexican
- **Rating Range**: 3.0 - 5.0

### Step 4: Data Merging
- **Join Type**: LEFT JOIN (to retain all orders)
- **Join Keys**: 
  - orders.user_id → users.user_id
  - orders.restaurant_id → restaurants.restaurant_id
- **Final Records**: 10,000 (no data loss)
- **Data Quality**: 0 missing values

### Step 5: Final Dataset Schema
```
Columns (11):
1. order_id (int)
2. user_id (int)
3. name (string)
4. city (string)
5. membership (string)
6. restaurant_id (int)
7. restaurant_name (string)
8. cuisine (string)
9. rating (float)
10. order_date (date)
11. total_amount (float)
```

---

## 📊 KEY ANALYSIS FINDINGS

### 1️⃣ ORDER TRENDS OVER TIME

**Monthly Performance Highlights:**
- **Peak Month**: March with 903 orders ($716,738.98 revenue)
- **Lowest Month**: June with 784 orders ($610,822.93 revenue)
- **Most Consistent Quarter**: Q1 with stable order volumes

**Quarterly Breakdown:**
- Q1 (Jan-Mar): 2,519 orders - $2,010,626.64
- Q2 (Apr-Jun): 2,440 orders - $1,945,348.72
- Q3 (Jul-Sep): 2,522 orders - $2,037,385.10
- Q4 (Oct-Dec): 2,519 orders - $2,018,263.66

**Insights:**
- Relatively stable order distribution throughout the year
- Slight dip in Q2 (April-June period)
- Strong finish in Q4 (Holiday season impact)

---

### 2️⃣ USER BEHAVIOR PATTERNS

**Customer Segmentation:**
- **Unique Active Users**: 2,883
- **Average Orders per User**: 3.47
- **Average Customer Lifetime Value**: $2,778.92
- **Order Frequency Distribution**:
  - 1 order: 344 users (12%)
  - 2 orders: 593 users (21%)
  - 3 orders: 713 users (25%)
  - 4+ orders: 1,233 users (42%)

**Top Customer Insights:**
- Highest spending customer: User_1515 with $11,556.49 (12 orders)
- Most frequent customer: User_2973 with 13 orders ($9,063.07)
- 42% of users are repeat customers (4+ orders)

**Customer Value Tiers:**
- High-value customers (Top 25%): $3,715+ total spend
- Medium-value customers (25-75%): $1,563 - $3,715
- New/Low-value customers (Bottom 25%): <$1,563

---

### 3️⃣ CITY-WISE PERFORMANCE

**Market Share Analysis:**

| City      | Orders | Revenue       | Share (%) | Avg Order | Active Users |
|-----------|--------|---------------|-----------|-----------|--------------|
| Bangalore | 2,751  | $2,206,946.58 | 27.55%    | $802.23   | 769          |
| Chennai   | 2,469  | $1,990,513.03 | 24.85%    | $806.20   | 728          |
| Pune      | 2,430  | $1,924,797.93 | 24.03%    | $792.10   | 704          |
| Hyderabad | 2,350  | $1,889,366.58 | 23.58%    | $803.99   | 682          |

**Key Insights:**
- Bangalore leads in both orders and revenue (27.55% market share)
- Chennai has the highest average order value ($806.20)
- Pune shows lower average order value but strong order count
- Market distribution is relatively balanced across all 4 cities

**City-Specific Cuisine Preferences:**
- Bangalore: Prefers Mexican ($571K) and Italian ($568K)
- Chennai: Strong preference for Mexican ($535K) and Chinese ($492K)
- Pune: Favors Indian cuisine ($519K) most
- Hyderabad: Mexican dominates ($500K)

---

### 4️⃣ CUISINE-WISE PERFORMANCE

**Cuisine Revenue Ranking:**

| Cuisine | Orders | Revenue       | Avg Order | Avg Rating |
|---------|--------|---------------|-----------|------------|
| Mexican | 2,581  | $2,085,503.09 | $808.02   | 4.02       |
| Italian | 2,532  | $2,024,203.80 | $799.45   | 4.04       |
| Indian  | 2,469  | $1,971,412.58 | $798.47   | 4.02       |
| Chinese | 2,418  | $1,930,504.65 | $798.39   | 4.10       |

**Key Insights:**
- Mexican cuisine leads with highest orders AND highest average order value
- Chinese cuisine has the best average rating (4.10) but lowest revenue
- Italian and Indian cuisines show strong middle-tier performance
- All cuisines maintain similar average order values ($798-$808 range)

---

### 5️⃣ MEMBERSHIP IMPACT - GOLD vs REGULAR

**Membership Comparison:**

| Metric                    | Gold       | Regular    | Difference |
|---------------------------|------------|------------|------------|
| Total Orders              | 4,987      | 5,013      | -26 (-0.5%)|
| Total Revenue             | $3,975,365 | $4,036,259 | -$60,894   |
| Avg Order Value           | $797.15    | $805.16    | -$8.01     |
| Unique Users              | 1,430      | 1,453      | -23        |
| Avg Orders per User       | 3.49       | 3.45       | +0.04      |

**Surprising Findings:**
- Regular members slightly outperform Gold in total revenue
- Regular members have marginally higher average order value
- Gold members show slightly higher order frequency per user
- Membership distribution is nearly 50-50 across the platform

**City-wise Membership Distribution:**
- Chennai: 54.15% Gold (highest Gold penetration)
- Pune: 52.84% Gold
- Hyderabad: 47.32% Gold
- Bangalore: 45.58% Gold (lowest Gold penetration)

**Insight:** The membership program shows balanced adoption but doesn't show strong differentiation in spending behavior. This suggests an opportunity to enhance Gold membership benefits.

---

### 6️⃣ REVENUE DISTRIBUTION & SEASONALITY

**Overall Revenue Statistics:**
- Total Revenue: $8,011,624.12
- Average Order: $801.16
- Median Order: $806.30
- Min Order: $100.20
- Max Order: $1,499.83
- Standard Deviation: $405.46

**Revenue Percentiles:**
- 10th percentile: $240.34 (low-value orders)
- 25th percentile: $446.31
- 50th percentile: $806.30 (median)
- 75th percentile: $1,149.23
- 90th percentile: $1,360.41 (high-value orders)
- 99th percentile: $1,487.82 (premium orders)

**Seasonal Performance:**

| Season | Orders | Revenue       | Avg Order |
|--------|--------|---------------|-----------|
| Spring | 2,559  | $2,051,264.77 | $801.59   |
| Summer | 2,494  | $1,994,369.96 | $799.67   |
| Fall   | 2,482  | $1,990,798.23 | $802.09   |
| Winter | 2,465  | $1,975,191.16 | $801.29   |

**Insights:**
- Spring shows highest order volume and revenue
- Very minimal seasonal variation (all seasons near 2,500 orders)
- Average order value remains consistent across all seasons
- No significant off-peak season identified

**Day-of-Week Patterns:**
- Weekend orders (Sat-Sun): Higher average order value ($808-$814)
- Weekday orders (Mon-Fri): Slightly lower but consistent ($788-$802)
- Sunday shows peak average order value ($813.86)

---

### 7️⃣ RESTAURANT RATINGS IMPACT

**Rating Category Performance:**

| Rating Category | Orders | Revenue       | Avg Order | Restaurants |
|----------------|--------|---------------|-----------|-------------|
| High (4-5)     | 5,203  | $4,157,357.01 | $799.03   | 258 (52%)   |
| Medium (3-4)   | 4,466  | $3,599,248.98 | $805.92   | 225 (45%)   |
| Low (0-3)      | 331    | $255,018.13   | $770.45   | 17 (3%)     |

**Key Insights:**
- High-rated restaurants (4-5 stars) capture 52% of all orders
- Medium-rated restaurants show highest average order value
- Low-rated restaurants account for only 3.3% of orders
- 52% of restaurants are high-rated, showing quality focus

**Top Performing Restaurants:**
1. Amma Biryani North Indian - 36 orders ($24,955)
2. Amma Cafe South Indian - 35 orders ($29,460)
3. Amma Delights Pure Veg - 32 orders ($23,953)
4. New Dhaba Punjabi - 32 orders ($23,069)

---

### 8️⃣ CROSS-ANALYSIS & ADDITIONAL INSIGHTS

**Cuisine Preference by Membership:**
- Gold Members: Prefer Mexican ($1,012,560) and Italian ($1,005,779)
- Regular Members: Also prefer Mexican ($1,072,943) and Italian ($1,018,425)
- Both segments show similar cuisine preferences

**Order Timing Patterns:**
- Monday: 1,418 orders ($1,137,568)
- Friday: 1,466 orders ($1,174,418)
- Sunday: Peak average order value ($813.86)
- Relatively consistent throughout the week

---

## 🎯 STRATEGIC RECOMMENDATIONS

### 1. Customer Retention & Growth
- **Focus on converting single-order customers**: 344 users (12%) have placed only 1 order
- **Develop loyalty programs** for 4+ order customers (42% of user base)
- **Target high-value customer segment** (Top 25% spending $3,715+)

### 2. Geographic Expansion
- **Bangalore opportunity**: Lowest Gold membership (45.58%) - room for premium tier growth
- **Chennai strength**: Highest Gold penetration (54.15%) - use as model market
- **Balance portfolio**: All cities show similar performance - maintain equal investment

### 3. Cuisine Strategy
- **Promote Mexican cuisine**: Leading in both orders and revenue
- **Leverage Chinese ratings**: Highest rated (4.10) but underperforming in revenue
- **Cross-sell opportunities**: Different cities prefer different cuisines

### 4. Membership Enhancement
- **Revamp Gold benefits**: Currently no significant spending difference vs Regular
- **Targeted incentives**: Gold members show higher frequency but not higher spend
- **City-specific offers**: Chennai and Pune show higher Gold adoption

### 5. Seasonal Campaigns
- **Q2 boost needed**: April-June shows slight dip in orders
- **Weekend promotions**: Capitalize on higher Sunday order values
- **Consistent year-round**: Minimal seasonality allows predictable operations

### 6. Restaurant Partnerships
- **Prioritize high-rated restaurants**: They capture 52% of orders
- **Support medium-rated partners**: They show highest average order values
- **Quality over quantity**: Focus on 4+ star restaurants for platform reputation

---

## 📈 BUSINESS METRICS SUMMARY

**Platform Health:**
- ✅ Stable order distribution throughout year
- ✅ Balanced city-wise performance
- ✅ High customer retention (42% with 4+ orders)
- ✅ Strong restaurant quality (52% rated 4+)

**Growth Opportunities:**
- 🎯 Convert 12% single-order customers to repeat buyers
- 🎯 Enhance Gold membership differentiation
- 🎯 Boost Q2 performance (slight seasonal dip)
- 🎯 Increase Bangalore Gold penetration (currently 45.58%)

**Risk Mitigation:**
- ⚠️ Membership tiers show minimal spending differentiation
- ⚠️ Low-rated restaurants (3% of orders) may impact brand
- ⚠️ Need to prevent customer churn from single-order segment

---

## 🔍 DATA QUALITY VALIDATION

✅ **No Missing Values**: All 10,000 records complete
✅ **Successful Joins**: 100% match rate on user_id and restaurant_id
✅ **Date Integrity**: All dates within 2023 calendar year
✅ **Revenue Validation**: All amounts within expected range ($100-$1,500)
✅ **Rating Consistency**: All ratings between 3.0-5.0

---

## 💾 OUTPUT FILES

1. **final_food_delivery_dataset.csv** - Complete merged dataset (10,000 rows × 11 columns)
2. **comprehensive_analysis.py** - Full analysis script
3. **merge_datasets.py** - Data integration script
4. **ANALYSIS_SUMMARY.md** - This document

---

## 📝 CONCLUSION

This analysis successfully integrated three disparate data sources (CSV, JSON, SQL) into a unified dataset and revealed comprehensive insights across temporal, behavioral, geographic, and categorical dimensions. The platform shows healthy fundamentals with opportunities for targeted growth through customer retention programs, membership enhancement, and strategic restaurant partnerships.

**Next Steps for Hackathon Participants:**
1. Use the final dataset as the single source of truth
2. Develop SQL queries for specific business questions
3. Create visualizations using Python/R
4. Build predictive models for order forecasting
5. Design recommendation systems for personalization

---

**Dataset Prepared By:** Claude (Anthropic)
**Date:** January 31, 2026
**Total Records:** 10,000 orders
**Time Period:** January 1, 2023 - December 31, 2023

---
