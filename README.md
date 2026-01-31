# Food Delivery Dataset Analysis - Hackathon Solution

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-1.3+-green.svg)](https://pandas.pydata.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)

## 📋 Project Overview

This repository contains a comprehensive analysis of a food delivery dataset as part of a data analytics hackathon. The project involves:

- **Data Integration**: Merging data from 3 different sources (CSV, JSON, SQL)
- **Data Analysis**: Answering 10 MCQs, 6 numerical questions, and 9 fill-in-the-blank questions
- **Business Insights**: Comprehensive analysis across multiple dimensions

## 📊 Dataset Information

- **Total Records**: 10,000 orders
- **Time Period**: January 1, 2023 - December 31, 2023
- **Geographic Coverage**: 4 cities (Bangalore, Chennai, Hyderabad, Pune)
- **Total Revenue**: $8,011,624.12

### Source Files:
1. `orders.csv` - Transactional order data (10,000 records)
2. `users.json` - User master data (3,000 users)
3. `restaurants.sql` - Restaurant master data (500 restaurants)

## 🗂️ Repository Structure

```
├── Food_Delivery_Analysis_Hackathon.ipynb  # Main Jupyter Notebook
├── final_food_delivery_dataset.csv         # Merged dataset
├── MCQ_ANSWERS.md                          # Multiple choice answers
├── NUMERICAL_ANSWERS.md                    # Numerical answers
├── FILLBLANK_ANSWERS.md                    # Fill-in-the-blank answers
├── ANALYSIS_SUMMARY.md                     # Comprehensive analysis report
└── README.md                               # This file
```

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

### Running the Notebook
```bash
jupyter notebook Food_Delivery_Analysis_Hackathon.ipynb
```

## 📈 Key Findings

### 1. **Temporal Trends**
- Peak order month: **March** (903 orders)
- Strongest quarter: **Q3** ($2,037,385.10)
- Relatively stable year-round performance

### 2. **User Behavior**
- **2,883** unique active users
- **42%** are repeat customers (4+ orders)
- Average customer lifetime value: **$2,778.92**

### 3. **Geographic Performance**
- **Bangalore** leads with 27.55% market share
- **Chennai** has highest average order value ($806.20)
- Balanced distribution across all 4 cities

### 4. **Cuisine Analysis**
- **Mexican** cuisine dominates (2,581 orders, $2.09M revenue)
- **Chinese** has highest rating (4.10) but lowest restaurant count (120)
- All cuisines maintain similar average order values ($798-$808)

### 5. **Membership Impact**
- Nearly **50-50 split** between Gold and Regular members
- Minimal spending differentiation between tiers
- Opportunity for enhanced Gold membership benefits

## 📝 Hackathon Answers

### Multiple Choice Questions (10)
All answers with detailed analysis available in `MCQ_ANSWERS.md`

**Quick Reference:**
1. Chennai
2. Mexican
3. \> 2000
4. 4.6 – 5.0
5. Chennai
6. Chinese
7. 50%
8. Ruchi Foods Chinese (among options)
9. Gold + Italian (among options)
10. Q3 (Jul–Sep)

### Numerical Answers (6)
All answers with verification available in `NUMERICAL_ANSWERS.md`

**Quick Reference:**
1. 4987
2. 1889367
3. 2883
4. 797.15
5. 3374
6. 1337

### Fill in the Blanks (9)
All answers with explanations available in `FILLBLANK_ANSWERS.md`

**Quick Reference:**
1. user_id
2. SQL
3. 10000
4. NaN
5. merge
6. users.json
7. restaurant_id
8. cuisine
9. multiple

## 🔍 Analysis Methodology

### Data Integration Process:
1. **Load CSV Data**: Orders from `orders.csv`
2. **Load JSON Data**: User information from `users.json`
3. **Parse SQL Data**: Restaurant details from `restaurants.sql`
4. **Merge Datasets**: LEFT JOIN on `user_id` and `restaurant_id`
5. **Quality Check**: Validate no missing values and data integrity

### Analysis Dimensions:
- Order trends over time (monthly, quarterly, seasonal)
- User behavior patterns (frequency, spending, segmentation)
- City-wise performance (revenue, market share)
- Cuisine-wise performance (popularity, profitability)
- Membership impact (Gold vs Regular)
- Revenue distribution and patterns
- Restaurant ratings impact
- Cross-analysis and correlations

## 📊 Visualizations

The notebook includes:
- Revenue by city (bar chart)
- Orders by cuisine (bar chart)
- Membership distribution (pie chart)
- Monthly trends (line chart)
- And more...

## 💡 Business Recommendations

1. **Customer Retention**: Target 344 single-order customers for conversion
2. **Membership Enhancement**: Differentiate Gold benefits to justify premium
3. **Seasonal Campaigns**: Boost Q2 performance with targeted promotions
4. **Quality Focus**: Prioritize partnerships with 4.5+ rated restaurants
5. **Geographic Strategy**: Increase Gold penetration in Bangalore (currently 45.58%)

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib & Seaborn**: Data visualization
- **Jupyter Notebook**: Interactive analysis environment

## 📧 Contact

For questions or feedback about this analysis:
- GitHub: [Your GitHub Profile]
- Email: [Your Email]

## 📄 License

This project is created for educational purposes as part of a hackathon submission.

---

**Date**: January 31, 2026  
**Version**: 1.0  
**Status**: ✅ Complete

---

### ⭐ If you find this analysis helpful, please star this repository!
