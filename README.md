# Coffee Shop Sales Analysis

## Project Overview
An exploratory data analysis project using Python to analyze six months of coffee shop sales data (January–June 2023).

The objective is to identify sales trends, understand product and store performance, and generate actionable business insights.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Excel

## Dataset Overview
- 149,116 transaction records
- 214,470 units sold
- 11 original columns
- 3 store locations
- 9 product categories
- Analysis period: January 1 – June 30, 2023

## Key Performance Indicators
| Metric | Result |
|---|---:|
| Total Revenue | $698,812.33 |
| Transaction Records | 149,116 |
| Units Sold | 214,470 |
| Average Revenue per Record | $4.69 |

*Average revenue per record is not the same as average order value.*

## Key Business Findings
- Coffee generated the highest revenue among product categories.
- Barista Espresso was the top revenue-generating product type.
- June recorded the highest monthly revenue.
- 10 AM was the peak revenue hour.
- Hell's Kitchen generated the highest revenue among the three stores.

## Visualizations

### Monthly Revenue Trend
![Monthly Revenue](outputs/charts/monthly_revenue_trend.png)

### Revenue by Product Category
![Category Revenue](outputs/charts/revenue_by_category.png)

### Top 5 Products by Revenue
![Top Products](outputs/charts/top_5_products_revenue.png)

### Hourly Revenue
![Hourly Revenue](outputs/charts/hourly_revenue.png)

### Store Revenue Comparison
![Store Revenue](outputs/charts/store_revenue_comparison.png)

### Revenue Distribution
![Revenue Distribution](outputs/charts/revenue_distribution.png)

## Project Workflow
1. Data loading and inspection
2. Data quality checks
3. Data cleaning and preparation
4. Feature engineering and revenue calculation
5. Exploratory data analysis
6. Grouping and aggregation
7. Data visualization
8. Business insights and recommendations
9. Automated text report generation

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

   `pip install -r requirements.txt`

3. Download the dataset and place it in a folder named `data`.
4. Ensure the Excel file is named `Coffee Shop Sales.xlsx`.
5. Run the Python script:

   `python Coffee_Shop_Sales_Analysis.py`

## Business Recommendations
- Investigate the reasons behind monthly revenue growth.
- Review product demand to support inventory planning.
- Evaluate hourly sales patterns to optimize staffing.
- Compare store performance to identify improvement opportunities.

## Limitations
The dataset contains sales information but does not include operating costs or expenses. Therefore, revenue findings should not be interpreted as profit.

## Conclusion
This project demonstrates the use of Python for data analysis, visualization, and business insight generation using a real-world-style retail sales dataset.
