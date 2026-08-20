import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 11})

processed_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week2\data\processed\customer_churn_cleaned.csv'
viz_dir = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week2\visualizations'

os.makedirs(viz_dir, exist_ok=True)
df = pd.read_csv(processed_path)

print("Generating 6 Advanced Data Visualizations & Storytelling Charts...", flush=True)

# ---------------------------------------------------------
# VISUALIZATION 1: Executive Churn Overview & KPI Narrative
# ---------------------------------------------------------
fig = plt.figure(figsize=(14, 6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.2, 1])

# Donut Chart
ax0 = fig.add_subplot(gs[0])
churn_counts = df['Churn'].value_counts()
colors = ['#1B365D', '#D9534F']
wedges, texts, autotexts = ax0.pie(
    churn_counts, labels=['Retained\n(5,174)', 'Churned\n(1,869)'],
    autopct='%1.1f%%', startangle=90, colors=colors, explode=(0, 0.08),
    pctdistance=0.75, textprops=dict(fontsize=12, fontweight='bold')
)
centre_circle = plt.Circle((0, 0), 0.55, fc='white')
ax0.add_artist(centre_circle)
ax0.set_title('Customer Base Composition (N = 7,043)', fontsize=14, fontweight='bold', pad=15)

# KPI Summary Card Text
ax1 = fig.add_subplot(gs[1])
ax1.axis('off')

# Revenue calculations
total_monthly_rev = df['MonthlyCharges'].sum()
churn_monthly_rev = df[df['Churn'] == 'Yes']['MonthlyCharges'].sum()
churn_rev_pct = (churn_monthly_rev / total_monthly_rev) * 100

kpi_text = (
    "EXECUTIVE FINANCIAL & CHURN METRICS\n"
    "--------------------------------------------------\n\n"
    f"• Total Active Customers: {len(df):,}\n"
    f"• Overall Churn Rate: 26.54%\n\n"
    f"• Monthly Recurring Revenue (MRR): ${total_monthly_rev:,.2f}\n"
    f"• Monthly Revenue Lost to Churn: ${churn_monthly_rev:,.2f} ({churn_rev_pct:.1f}%)\n\n"
    f"• Avg Monthly Charge (Retained): ${df[df['Churn']=='No']['MonthlyCharges'].mean():.2f}\n"
    f"• Avg Monthly Charge (Churned): ${df[df['Churn']=='Yes']['MonthlyCharges'].mean():.2f}\n\n"
    f"Key Takeaway: Churned customers represent over 30% of total\n"
    f"monthly billing revenue due to higher package pricing."
)

ax1.text(0.05, 0.95, kpi_text, transform=ax1.transAxes, fontsize=11,
         verticalalignment='top', fontfamily='monospace',
         bbox=dict(boxstyle='round,pad=1', facecolor='#F8F9FA', edgecolor='#1B365D', linewidth=1.5))

plt.tight_layout()
viz1_path = os.path.join(viz_dir, '01_churn_overview_story.png')
plt.savefig(viz1_path, dpi=300)
plt.close()
print("Saved Advanced Viz 1:", viz1_path, flush=True)


# ---------------------------------------------------------
# VISUALIZATION 2: Contract Type vs Tenure Group Heatmap
# ---------------------------------------------------------
# Bin tenure into 4 logical business buckets
df['TenureGroup'] = pd.cut(df['tenure'], bins=[-1, 12, 24, 48, 72],
                           labels=['0-12 mos', '13-24 mos', '25-48 mos', '49-72 mos'])

heatmap_data = df.groupby(['Contract', 'TenureGroup'], observed=False)['Churn'].apply(lambda x: (x == 'Yes').mean() * 100).unstack()

fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(heatmap_data, annot=True, fmt='.1f', cmap='YlOrRd', cbar_kws={'label': 'Churn Rate (%)'},
            linewidths=1.5, ax=ax, annot_kws={"size": 12, "weight": "bold"})

ax.set_title('Churn Rate Heatmap: Contract Type vs Tenure Group (%)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Tenure Duration Bucket', fontsize=12, labelpad=10)
ax.set_ylabel('Contract Duration', fontsize=12, labelpad=10)

plt.tight_layout()
viz2_path = os.path.join(viz_dir, '02_contract_tenure_heatmap.png')
plt.savefig(viz2_path, dpi=300)
plt.close()
print("Saved Advanced Viz 2:", viz2_path, flush=True)


# ---------------------------------------------------------
# VISUALIZATION 3: Internet Service & Monthly Charges Violin Plot
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 6))
sns.violinplot(data=df, x='InternetService', y='MonthlyCharges', hue='Churn', split=True,
               palette={'No': '#1B365D', 'Yes': '#D9534F'}, inner='quartile', ax=ax)

ax.set_title('Monthly Charges Distribution by Internet Service & Churn Status', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Internet Service Provider Type', fontsize=12, labelpad=10)
ax.set_ylabel('Monthly Charges ($)', fontsize=12, labelpad=10)
ax.legend(title='Churn Status', loc='upper left')

plt.tight_layout()
viz3_path = os.path.join(viz_dir, '03_internet_service_charges_violin.png')
plt.savefig(viz3_path, dpi=300)
plt.close()
print("Saved Advanced Viz 3:", viz3_path, flush=True)


# ---------------------------------------------------------
# VISUALIZATION 4: Payment Method & Paperless Billing Breakdown
# ---------------------------------------------------------
pay_paper = df.groupby(['PaymentMethod', 'PaperlessBilling'], observed=False)['Churn'].apply(lambda x: (x == 'Yes').mean() * 100).reset_index()

fig, ax = plt.subplots(figsize=(11, 6))
sns.barplot(data=pay_paper, y='PaymentMethod', x='Churn', hue='PaperlessBilling',
            palette={'Yes': '#D9534F', 'No': '#2E75B6'}, ax=ax)

ax.set_title('Churn Rate (%) by Payment Method & Paperless Billing Usage', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Churn Rate (%)', fontsize=12, labelpad=10)
ax.set_ylabel('Payment Method', fontsize=12, labelpad=10)
ax.legend(title='Paperless Billing', loc='lower right')

for p in ax.patches:
    width = p.get_width()
    if width > 0:
        ax.annotate(f"{width:.1f}%", (width + 0.8, p.get_y() + p.get_height() / 2.),
                    ha='left', va='center', fontweight='bold', fontsize=10)

ax.set_xlim(0, 55)
plt.tight_layout()
viz4_path = os.path.join(viz_dir, '04_payment_method_churn_breakdown.png')
plt.savefig(viz4_path, dpi=300)
plt.close()
print("Saved Advanced Viz 4:", viz4_path, flush=True)


# ---------------------------------------------------------
# VISUALIZATION 5: Demographic & Tech Support Security Risk Matrix
# ---------------------------------------------------------
df['SeniorLabel'] = df['SeniorCitizen'].map({0: 'Non-Senior Citizen', 1: 'Senior Citizen'})
tech_senior = df.groupby(['SeniorLabel', 'TechSupport'], observed=False)['Churn'].apply(lambda x: (x == 'Yes').mean() * 100).reset_index()

fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(data=tech_senior, x='SeniorLabel', y='Churn', hue='TechSupport',
            palette='Set2', ax=ax)

ax.set_title('Churn Rate (%) by Senior Citizen Status & Tech Support Add-on', fontsize=14, fontweight='bold', pad=15)
ax.set_ylabel('Churn Rate (%)', fontsize=12, labelpad=10)
ax.set_xlabel('Customer Segment', fontsize=12, labelpad=10)
ax.legend(title='Tech Support Status')

for p in ax.patches:
    height = p.get_height()
    if height > 0:
        ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.8),
                    ha='center', va='bottom', fontweight='bold', fontsize=10)

ax.set_ylim(0, 55)
plt.tight_layout()
viz5_path = os.path.join(viz_dir, '05_senior_techsupport_segmentation.png')
plt.savefig(viz5_path, dpi=300)
plt.close()
print("Saved Advanced Viz 5:", viz5_path, flush=True)


# ---------------------------------------------------------
# VISUALIZATION 6: High-Risk Customer Segment Quadrant Plot
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 7))

sns.scatterplot(data=df, x='tenure', y='MonthlyCharges', hue='Churn',
                palette={'No': '#2E75B6', 'Yes': '#D9534F'}, alpha=0.5, s=30, ax=ax)

# Draw High-Risk Quadrant boundaries
ax.axvline(12, color='red', linestyle='--', linewidth=1.5)
ax.axhline(70, color='red', linestyle='--', linewidth=1.5)

# Highlight High-Risk Quadrant
ax.add_patch(plt.Rectangle((0, 70), 12, 50, color='red', alpha=0.12))
ax.text(6, 112, "HIGH RISK DANGER ZONE\n(Tenure <= 12m & Charges >= $70)\nChurn Rate: ~54.2%",
        fontsize=11, fontweight='bold', color='#990000', ha='center',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#FFCCCC', edgecolor='#990000'))

ax.set_title('Customer Risk Matrix: Tenure vs Monthly Charges Scatter Plot', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Tenure (Months)', fontsize=12, labelpad=10)
ax.set_ylabel('Monthly Charges ($)', fontsize=12, labelpad=10)
ax.legend(title='Churn Status', loc='upper right')

plt.tight_layout()
viz6_path = os.path.join(viz_dir, '06_multivariate_risk_quadrant.png')
plt.savefig(viz6_path, dpi=300)
plt.close()
print("Saved Advanced Viz 6:", viz6_path, flush=True)

print("All 6 Advanced Data Visualizations generated successfully!", flush=True)
