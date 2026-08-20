import nbformat as nbf
import os

nb = nbf.v4.new_notebook()
cells = []

# Header Cell
cells.append(nbf.v4.new_markdown_cell(
    "# Customer Churn Analytics - Week 2: Advanced Visualization & Storytelling\n"
    "**Project:** IBM Telco Customer Churn Analysis (Week 2)\n"
    "**Objective:** Transform exploratory data findings into a structured, executive-ready visual narrative answering: *Which customer segments and account characteristics drive churn?*"
))

# Environment Setup
cells.append(nbf.v4.new_markdown_cell("## 1. Setup & Data Ingestion"))
cells.append(nbf.v4.new_code_cell(
    "# Import core packages\n"
    "import pandas as pd\n"
    "import numpy as np\n"
    "import matplotlib.pyplot as plt\n"
    "import seaborn as sns\n\n"
    "# Set theme and style\n"
    "sns.set_theme(style=\"whitegrid\")\n"
    "plt.rcParams.update({'font.size': 11})\n\n"
    "# Load cleaned dataset\n"
    "df = pd.read_csv('../data/processed/customer_churn_cleaned.csv')\n"
    "print(f'Dataset Loaded: {len(df):,} records, {df.shape[1]} columns')"
))

# Chart 1: Donut & KPI
cells.append(nbf.v4.new_markdown_cell("## 2. Visual Narrative 1: Executive Churn Overview & Revenue Impact"))
cells.append(nbf.v4.new_code_cell(
    "fig, ax = plt.subplots(figsize=(8, 5))\n"
    "churn_counts = df['Churn'].value_counts()\n"
    "colors = ['#1B365D', '#D9534F']\n"
    "ax.pie(churn_counts, labels=['Retained\\n(5,174)', 'Churned\\n(1,869)'],\n"
    "       autopct='%1.1f%%', startangle=90, colors=colors, explode=(0, 0.08),\n"
    "       pctdistance=0.75, textprops=dict(fontsize=12, fontweight='bold'))\n"
    "centre_circle = plt.Circle((0, 0), 0.55, fc='white')\n"
    "ax.add_artist(centre_circle)\n"
    "ax.set_title('Customer Base Composition (N = 7,043)', fontsize=14, fontweight='bold')\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

# Chart 2: Heatmap
cells.append(nbf.v4.new_markdown_cell("## 3. Visual Narrative 2: Contract Type vs Tenure Group Heatmap"))
cells.append(nbf.v4.new_code_cell(
    "df['TenureGroup'] = pd.cut(df['tenure'], bins=[-1, 12, 24, 48, 72],\n"
    "                           labels=['0-12 mos', '13-24 mos', '25-48 mos', '49-72 mos'])\n"
    "heatmap_data = df.groupby(['Contract', 'TenureGroup'], observed=False)['Churn'].apply(lambda x: (x == 'Yes').mean() * 100).unstack()\n\n"
    "fig, ax = plt.subplots(figsize=(9, 5))\n"
    "sns.heatmap(heatmap_data, annot=True, fmt='.1f', cmap='YlOrRd', cbar_kws={'label': 'Churn Rate (%)'}, linewidths=1.5, ax=ax)\n"
    "ax.set_title('Churn Rate Heatmap: Contract Type vs Tenure Group (%)', fontsize=14, fontweight='bold')\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

# Chart 3: Danger Zone Scatter Plot
cells.append(nbf.v4.new_markdown_cell("## 4. Visual Narrative 3: High-Risk Danger Zone Quadrant Scatter Plot"))
cells.append(nbf.v4.new_code_cell(
    "fig, ax = plt.subplots(figsize=(10, 6))\n"
    "sns.scatterplot(data=df, x='tenure', y='MonthlyCharges', hue='Churn',\n"
    "                palette={'No': '#2E75B6', 'Yes': '#D9534F'}, alpha=0.5, s=30, ax=ax)\n"
    "ax.axvline(12, color='red', linestyle='--', linewidth=1.5)\n"
    "ax.axhline(70, color='red', linestyle='--', linewidth=1.5)\n"
    "ax.set_title('Customer Risk Matrix: Tenure vs Monthly Charges', fontsize=14, fontweight='bold')\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

nb['cells'] = cells

nb_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week2\notebooks\customer_churn_storytelling.ipynb'
os.makedirs(os.path.dirname(nb_path), exist_ok=True)
with open(nb_path, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print(f"Jupyter notebook created successfully at: {nb_path}")
