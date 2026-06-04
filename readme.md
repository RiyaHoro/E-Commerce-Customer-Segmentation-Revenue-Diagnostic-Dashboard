# E-Commerce Customer Segmentation & Revenue Diagnostic Dashboard

## 📊 Project Overview
This project transforms over 540,000 lines of raw, large-scale international transactional retail logs from `online_retail.csv` into an interactive executive decision-making framework. By performing rigorous data health checks, cleaning transactional anomalies via Excel (`TRIM`, `CLEAN`, `SUBSTITUTE`), and executing behavioral customer segmentation, this project translates messy database invoice tables into clear, actionable business strategies designed to optimize customer retention and maximize marketing ROI.

## 🛠️ Tech Stack & Tools
* **Data Visualization:** Google Looker Studio (formerly Data Studio)
* **Data Wrangling & Extraction:** Microsoft Excel (Advanced Whitespace Stripping & Functions)
* **Analytics Framework:** RFM (Recency, Frequency, Monetary) Segmentation Matrix Logic

## 📈 Live Interactive Dashboard
*🔗 [Click here to view the Interactive Live Dashboard](https://datastudio.google.com/s/tnri34cvnc8)*

### Dashboard Interface Preview
#### 🌍 Global Operations View
![Global Dashboard](Dashboard.png)

#### 🇳🇱 Regional Deep-Dive: Netherlands
![Netherlands Dashboard](Netherlands_dashboard.png)

#### 🇬🇧 Regional Deep-Dive: United Kingdom
![United Kingdom Dashboard](UK.png)
---

## 🎯 Key Business Insights & Features Developed

### 1. Revenue & Operations Diagnostics
* **Executive Health Scorecards:** Monitors high-level enterprise health tracking Gross Cleaned Revenue (**$8.91M**), Total Unique Active Customers (**4,338**), and Total Transaction/Invoice Counts.
* **Top-Selling Product Inventory Matrix:** Integrated an operational data table sorting inventory lines by highest quantity sold and individual unit margins to highlight primary stock drivers.
* **Geographical Concentration Map:** Visualized geographical revenue distributions across international borders, enabling regional sales managers to map expanding cross-border target zones (with the UK highlighting major volume).

### 2. Behavioral Customer Tiering (Individual Average Value Diagnostics)
Implemented custom logical expressions (`CASE` statements) inside the data reporting engine to group customer accounts dynamically by individual value. The metrics break down into:
* **VIP / High Spenders (>$5,000 total spend):** Isolates a premium bracket of **275 elite accounts** driving a massive **$4.80M** in revenue. While small in headcount, this segment commands the highest individual average value per account (**$17,460.98**).
* **Core Loyal Customers ($1,000 - $5,000 total spend):** Tracks a stable core engine of **1,393 accounts** bringing in **$3.00M** in highly consistent baseline sales.
* **Low-Volume / Occasional (<$1,000 total spend):** Spotlights **2,670 long-tail clients** contributing **$1.10M**. Excellent target group for automated, low-cost email discount reactivations.

---

## 🗃️ Data Cleaning & Health Check Documentation
To ensure flawless reporting compliance and avoid skewed revenue tracking, the raw database was audited and processed using the following validation pipeline:

1.  **Cancellation Removal:** Stripped out negative inventory metrics and transaction entries starting with invoice prefix code **'C'** to ensure zero negative balance skewing.
2.  **Boundary Constraints:** Enforced domain validation filters to eliminate records containing `Quantity <= 0` or `UnitPrice <= 0`.
3.  **Missing Token Purging:** Cleaned out **135,080 anonymous guest transactions** lacking an established `CustomerID` to secure user cohort tracking reliability.
4.  **Whitespace & Suffix Stripping:** Eliminated trailing invisible non-breaking spaces (`CHAR(160)`) and structural text alignments across the `Description` and `StockCode` columns via Excel nesting to ensure group filters function correctly.
5.  **Feature Engineering:** Formulated clean transactional tracking blocks by vectorizing: 
    $$\text{Revenue} = \text{Quantity} \times \text{UnitPrice}$$

---

## 📈 Strategic Business Impact (How This Helps the Business)
* **Protects 54% of Income Stream:** The dashboard reveals that a mere **6.3% of the customer base** (the 275 VIPs) commands **over 54% of total enterprise revenue**. This warns executive management that retaining these top accounts is critical to corporate stability.
* **Lowers Customer Acquisition Costs (CAC):** Instead of spending money on expensive open display advertising, marketing teams can use these cohorts to run automated win-back promotions specifically targeting customer IDs falling out of the "Core Loyalist" thresholds before they churn.