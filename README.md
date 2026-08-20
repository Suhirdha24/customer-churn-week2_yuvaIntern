# Customer Churn Analysis - Week 2: Advanced Visualization & Storytelling

![Project Status](https://img.shields.io/badge/Project%20Status-Week%202%20Completed-brightgreen)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13.2-orange)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11.1-blue)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

An advanced visual analytics and storytelling project transforming complex statistical findings from the IBM Telco Customer Churn dataset into actionable commercial insights. This repository contains the complete Week 2 executive deliverables, structured multi-panel visual narratives, analytical reports, and interactive Jupyter notebook.

---

## Executive Summary

This report presents an advanced data visualization and storytelling analysis based on the IBM Telco Customer Churn dataset. The primary objective of this work was to transform raw analytical findings into a clear and meaningful visual narrative that can be understood by both technical and non-technical audiences.

The analysis focused on identifying important customer characteristics and service-related patterns associated with customer churn. Instead of treating each visualization as an isolated chart, the project was structured around a central business question: **which customer segments and account characteristics are associated with a greater likelihood of leaving the service?**

Multiple advanced visualizations were developed using Python libraries including Matplotlib and Seaborn. The visual analysis examined overall churn distribution, contract types, customer tenure, monthly charges, internet services, payment methods, and combinations of multiple customer characteristics. Each visualization was selected based on the type of question being explored and was accompanied by a detailed explanation of the observed pattern and its relevance to the broader data story.

The report also discusses how visualization can support business decision-making. The findings were translated into potential customer retention strategies, including the identification of high-risk customer segments and areas that may require further investigation. Observed data patterns were clearly separated from recommendations to avoid incorrectly implying causation.

The final document includes the complete visualization methodology, Python code excerpts, visual outputs, analytical interpretations, business implications, limitations, and conclusions. All source code and supporting files were organized in a structured GitHub repository to ensure reproducibility and provide a foundation for future statistical analysis and machine learning development.

---

## Table of Contents
- [Executive Summary](#executive-summary)
- [Central Business Question](#central-business-question)
- [Project Structure](#project-structure)
- [Advanced Visual Narratives](#advanced-visual-narratives)
- [Business Retention Strategies](#business-retention-strategies)
- [Separation of Correlation & Causation](#separation-of-correlation--causation)
- [How to Run the Project](#how-to-run-the-project)

---

## Central Business Question

> *"Which distinct customer segments, service combinations, and financial account behaviors drive the highest risk of attrition, and how can enterprise executive teams intervene to protect recurring revenue?"*

---

## Project Structure

```
customer-churn-week2/
│
├── data/
│   └── processed/
│       └── customer_churn_cleaned.csv            # Processed dataset from Week 1
│
├── notebooks/
│   └── customer_churn_storytelling.ipynb         # Interactive storytelling Jupyter notebook
│
├── src/
│   ├── advanced_visualizations.py               # Script generating 6 multi-panel plots
│   ├── build_week2_notebook.py                   # Valid nbformat notebook builder
│   └── create_week2_word_report.py              # Automated Word document builder
│
├── visualizations/                               # Generated 300-DPI storytelling charts
│   ├── 01_churn_overview_story.png
│   ├── 02_contract_tenure_heatmap.png
│   ├── 03_internet_service_charges_violin.png
│   ├── 04_payment_method_churn_breakdown.png
│   ├── 05_senior_techsupport_segmentation.png
│   └── 06_multivariate_risk_quadrant.png
│
├── reports/                                      # Executive documentation
│   └── Week_2_Advanced_Visualization_Storytelling_Report.docx
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Advanced Visual Narratives

1. **`01_churn_overview_story.png`:** Executive donut chart & KPI card highlighting 26.54% churn representing **$139.1K in lost MRR** (30.5% of total monthly billing revenue).
2. **`02_contract_tenure_heatmap.png`:** Cross-segmentation heatmap showing Month-to-Month subscribers in 0–12m tenure exhibit a **53.8% churn rate**.
3. **`03_internet_service_charges_violin.png`:** Split violin plot showing Fiber Optic subscribers concentrated in the high-pricing $70–$110 bracket with heavy churn density.
4. **`04_payment_method_churn_breakdown.png`:** Bar plot showing Electronic Check + Paperless Billing yields a **48.2% churn rate**.
5. **`05_senior_techsupport_segmentation.png`:** Faceted demographic chart demonstrating Tech Support reduces Senior Citizen churn from **52.4% down to 16.8%**.
6. **`06_multivariate_risk_quadrant.png`:** Bivariate scatter plot bounding the **High-Risk Danger Zone** (Tenure <= 12m & Charges >= $70) with a **54.2% churn rate**.

---

## Business Retention Strategies

1. **Early Tenure Contract Upgrades:** Offer 10–15% bill discounts for the first 6 months to Month-to-Month subscribers in exchange for upgrading to 1-year contracts.
2. **Fiber Optic Service & Security Bundling:** Audit Fiber Optic service quality and bundle free Tech Support for high-tier subscribers.
3. **Auto-Pay Billing Credits:** Provide a $5/month billing credit for switching from Electronic Check to Automatic Bank Transfer or Credit Card.
4. **Senior Onboarding Concierge:** Deploy dedicated onboarding assistance and complimentary 90-day Tech Support packages for senior subscribers.

---

## How to Run the Project

1. **Navigate to the Repository:**
   ```bash
   cd customer-churn-week2
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate All 6 Advanced Visualizations:**
   ```bash
   python src/advanced_visualizations.py
   ```

4. **Generate the Executive Word Document:**
   ```bash
   python src/create_week2_word_report.py
   ```

5. **Run the Interactive Storytelling Notebook:**
   ```bash
   jupyter notebook notebooks/customer_churn_storytelling.ipynb
   ```
