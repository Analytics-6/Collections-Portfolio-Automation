
# Collections-Portfolio-Automation

Automating Collections Portfolio Monitoring with Python and Tableau

## Table of Contents

- [Project Overview](#project-overview)
- [Tools](#tools)
- [About the Project](#about-the-project)
- [Tableau Dashboard](#tableau-dashboard)
- [Data Disclaimer](#data-disclaimer)

### Project Overview

Built a Python pipeline that combines synthetic account, payment, and contact records into a single dataset for collections reporting. The Tableau dashboard shows how much was collected, what remains outstanding, and where overdue balances are concentrated.

### Tools

- **Python and pandas** — data exploration, cleaning, transformation, and validation
- **Tableau Public** — portfolio reporting and visualization

### About the Project

**The Situation** — Account balances, payments, and customer contact activity were stored in three separate CSV files. A collections analyst needed a single account-level view to monitor balances, delinquency, and collection priorities.

**Given Task** — Build a repeatable workflow to clean and combine the source files, calculate portfolio metrics, and publish the results in Tableau.

**1st Objective — Explore and Clean the Source Data**

- Profiled the three CSV files for missing values, duplicate IDs, and invalid dates or amounts.
- Standardized date and numeric fields, removed duplicates, and exported clean and rejected records separately.

**2nd Objective — Build an Account-Level Portfolio**

- Summarized payments by account, including total payments, payment count, and last payment date.
- Summarized contact activity by account, including contact count, last contact date, and promises to pay.
- Joined both summaries to the cleaned account data, retaining accounts with no payment or contact activity.

**3rd Objective — Calculate Metrics and Assign Priorities**

- Calculated remaining balance, collection rate, and days past due.
- Grouped accounts into delinquency buckets and assigned Low, Medium, High, or Critical collection priority.
- Flagged 4 of the 14 accounts as Critical under the project's priority rules.

**4th Objective — Validate and Visualize Portfolio Performance**

- Checked the final dataset for duplicate or missing account IDs, negative balances, invalid collection rates, and missing priority classifications.
- The synthetic portfolio showed **$119,200 in current balance**, **$9,375 in payments**, and **$109,825 remaining**, for an overall collection rate of **7.86%**.
- Critical accounts held **$54,650 in remaining balance**, nearly half of the portfolio's outstanding balance. **6 accounts** fell into the **90+ Days** delinquency bucket.

### Tableau Dashboard

[View Collections Portfolio Performance on Tableau Public](https://public.tableau.com/app/profile/srikiran.surapaneni/viz/CollectionsPortfolioPerformance/CollectionsPortfolioDashboard)

![Collections Portfolio Performance dashboard](./collections-portfolio-dashboard.png)

### Data Disclaimer

This project uses synthetic data for learning and portfolio demonstration. It contains no real customer records or confidential banking information.