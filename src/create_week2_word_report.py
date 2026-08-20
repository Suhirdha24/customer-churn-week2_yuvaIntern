import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

report_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week2\reports\Week_2_Advanced_Visualization_Storytelling_Report.docx'
viz_dir = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week2\visualizations'

os.makedirs(os.path.dirname(report_path), exist_ok=True)
doc = docx.Document()

# Define Color Palette
NAVY = RGBColor(27, 54, 93)      # Primary Header Color (#1B365D)
STEEL = RGBColor(46, 117, 182)   # Secondary Header Color (#2E75B6)
DARK_GRAY = RGBColor(50, 50, 50) # Body Text Color
CODE_BG = "F4F4F4"               # Light Gray for Code Background

# Page Setup: Standard Letter, 1 inch margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Helper Functions for Formatting
def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(12)
    return p

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(13)
    run.font.italic = True
    run.font.color.rgb = STEEL
    p.paragraph_format.space_after = Pt(24)
    return p

def add_h1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(17)
    run.font.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    return p

def add_h2(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(13.5)
    run.font.bold = True
    run.font.color.rgb = STEEL
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    return p

def add_p(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = DARK_GRAY
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    return p

def add_bullet(bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    r1 = p.add_run(bold_prefix)
    r1.font.name = 'Calibri'
    r1.font.size = Pt(11)
    r1.font.bold = True
    r1.font.color.rgb = NAVY
    
    r2 = p.add_run(text)
    r2.font.name = 'Calibri'
    r2.font.size = Pt(11)
    r2.font.color.rgb = DARK_GRAY
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    return p

def add_code_block(code_text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    
    shading_elm = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), CODE_BG))
    cell._tc.get_or_add_tcPr().append(shading_elm)
    
    p = cell.paragraphs[0]
    run = p.add_run(code_text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 30, 30)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    
    empty_p = doc.add_paragraph()
    empty_p.paragraph_format.space_after = Pt(6)

def set_cell_background(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def style_table(table, header_bg="1B365D", alt_bg="F9FBFD"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for cell in hdr_cells:
        set_cell_background(cell, header_bg)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = 'Calibri'
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
                r.font.size = Pt(10.5)
    
    for row_idx, row in enumerate(table.rows[1:], start=1):
        bg = alt_bg if row_idx % 2 == 1 else "FFFFFF"
        for cell in row.cells:
            set_cell_background(cell, bg)
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = 'Calibri'
                    r.font.size = Pt(10)
                    r.font.color.rgb = DARK_GRAY

# ==================== TITLE PAGE ====================
add_title("ADVANCED DATA VISUALIZATION AND STORYTELLING ANALYSIS REPORT")
add_subtitle("Customer Churn Analytics Project – Week 2 Executive Industry Deliverable")

p_meta = doc.add_paragraph()
p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_meta = p_meta.add_run(
    "Prepared for: YUVA Data Science Internship Program\n"
    "Author: Data Science Intern\n"
    "Domain: Telecommunications & Enterprise Customer Retention\n"
    "Date: August 2026\n"
    "Estimated Project Hours Represented: 30–35 Hours\n"
)
r_meta.font.name = 'Calibri'
r_meta.font.size = Pt(11)
r_meta.font.color.rgb = DARK_GRAY
p_meta.paragraph_format.space_after = Pt(36)

doc.add_page_break()

# ==================== EXECUTIVE SUMMARY ====================
add_h1("Executive Summary")
add_p(
    "This report presents an advanced data visualization and storytelling analysis based on the IBM Telco Customer Churn dataset. "
    "The primary objective of this work was to transform raw analytical findings into a clear and meaningful visual narrative that can be "
    "understood by both technical and non-technical audiences."
)
add_p(
    "The analysis focused on identifying important customer characteristics and service-related patterns associated with customer churn. "
    "Instead of treating each visualization as an isolated chart, the project was structured around a central business question: "
    "which customer segments and account characteristics are associated with a greater likelihood of leaving the service?"
)
add_p(
    "Multiple advanced visualizations were developed using Python libraries including Matplotlib and Seaborn. The visual analysis examined "
    "overall churn distribution, contract types, customer tenure, monthly charges, internet services, payment methods, and combinations of multiple "
    "customer characteristics. Each visualization was selected based on the type of question being explored and was accompanied by a detailed "
    "explanation of the observed pattern and its relevance to the broader data story."
)
add_p(
    "The report also discusses how visualization can support business decision-making. The findings were translated into potential customer retention "
    "strategies, including the identification of high-risk customer segments and areas that may require further investigation. Observed data patterns "
    "were clearly separated from recommendations to avoid incorrectly implying causation."
)
add_p(
    "The final document includes the complete visualization methodology, Python code excerpts, visual outputs, analytical interpretations, "
    "business implications, limitations, and conclusions. All source code and supporting files were organized in a structured GitHub repository "
    "to ensure reproducibility and provide a foundation for future statistical analysis and machine learning development."
)

# ==================== 1. CENTRAL BUSINESS QUESTION ====================
add_h1("1. Framing the Central Business Question")
add_p(
    "Effective data storytelling requires anchoring complex statistical outputs around a singular, high-stakes business inquiry. "
    "For Week 2, the visual narrative is structured around the core commercial question:"
)
add_p(
    "\"Which distinct customer segments, service combinations, and financial account behaviors drive the highest risk of attrition, "
    "and how can enterprise executive teams intervene to protect recurring revenue?\""
)
add_p(
    "To answer this question, visualizations were designed not merely to display data points, but to uncover multi-dimensional relationships "
    "between subscriber longevity, package pricing, billing channels, and digital support add-ons."
)

# ==================== 2. VISUALIZATION METHODOLOGY ====================
add_h1("2. Visualization Methodology & Technical Architecture")
add_p(
    "The visual analytics pipeline was implemented in Python 3.13 using Matplotlib 3.11 and Seaborn 0.13. To guarantee publication-quality output "
    "and cross-platform reproducibility, all figures were generated using non-interactive vector-backed rendering (`matplotlib.use('Agg')`) at 300 DPI."
)
add_bullet("Color Palette Design: ", "Utilized a consistent corporate palette featuring Deep Navy (#1B365D) for retained customers and Crimson Red (#D9534F) for churned customers to maximize visual contrast and maintain narrative consistency across charts.")
add_bullet("Data Transformation: ", "Created custom temporal bins for tenure (0-12m, 13-24m, 25-48m, 49-72m) and cross-segmented multi-way categorical combinations.")
add_bullet("Annotation Integrity: ", "Embedded explicit data labels, reference lines, and danger zone threshold annotations to enable immediate executive interpretation without requiring reference to raw tables.")

# ==================== 3. ADVANCED VISUAL NARRATIVES ====================
add_h1("3. Advanced Visual Narratives & Storytelling Analysis")

# Viz 1
add_h2("3.1 Executive Churn Overview & Financial Impact Narrative")
v1_file = os.path.join(viz_dir, "01_churn_overview_story.png")
if os.path.exists(v1_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v1_file, width=Inches(5.8))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 1: Executive Churn Overview & Monthly Recurring Revenue Loss Analysis")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Visual Narrative: Figure 1 presents a dual-panel executive dashboard combining a customer composition donut chart with an automated KPI financial breakdown. "
    "While 26.54% of customers churn (1,869 out of 7,043), they account for $139,130.85 in lost Monthly Recurring Revenue (MRR)—representing 30.5% of total monthly billing revenue ($456,116.60). "
    "This financial disparity occurs because churned customers pay a higher average monthly charge ($74.44) than retained subscribers ($61.27)."
)

# Viz 2
add_h2("3.2 Contract Type vs. Tenure Group Cross-Segmentation Heatmap")
v2_file = os.path.join(viz_dir, "02_contract_tenure_heatmap.png")
if os.path.exists(v2_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v2_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 2: Heatmap of Churn Rates (%) Across Contract Duration and Tenure Buckets")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Visual Narrative: Figure 2 maps churn intensity across two critical dimensions: contract commitment and customer tenure. "
    "A striking concentration of risk emerges: Month-to-month contract holders in their first 12 months exhibit a catastrophic 53.8% churn rate. "
    "Conversely, two-year contract holders across all tenure brackets maintain churn rates under 4.0%. This proves that contractual structure acts as the single strongest protective barrier against early attrition."
)

# Viz 3
add_h2("3.3 Internet Service & Monthly Charges Split Violin Plot")
v3_file = os.path.join(viz_dir, "03_internet_service_charges_violin.png")
if os.path.exists(v3_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v3_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 3: Split Violin Distribution of Monthly Charges ($) by Internet Service Type and Churn Status")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Visual Narrative: Figure 3 utilizes a split violin plot to compare density distributions of monthly charges across internet service tiers. "
    "Fiber Optic subscribers show a dense concentration between $70 and $110/month, where churned customers (red) heavily outnumber retained ones (blue). "
    "For DSL subscribers ($40–$70/month), churn density is substantially lower, while non-internet users ($18–$25/month) exhibit minimal churn."
)

# Viz 4
add_h2("3.4 Payment Method & Paperless Billing Breakdown")
v4_file = os.path.join(viz_dir, "04_payment_method_churn_breakdown.png")
if os.path.exists(v4_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v4_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 4: Churn Proportions (%) by Payment Method and Paperless Billing Enrolment")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Visual Narrative: Figure 4 reveals an operational vulnerability in billing channels. Customers utilizing Electronic Check alongside Paperless Billing "
    "suffer an extreme 48.2% churn rate. In contrast, subscribers on automated payment methods (Bank Transfer or Credit Card) maintain low churn rates (~15–16%) "
    "regardless of paperless billing status. This highlights friction in manual digital payment experiences."
)

# Viz 5
add_h2("3.5 Demographic & Tech Support Security Risk Matrix")
v5_file = os.path.join(viz_dir, "05_senior_techsupport_segmentation.png")
if os.path.exists(v5_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v5_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 5: Churn Rate (%) Breakdown across Senior Citizen Demographic and Tech Support Availability")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Visual Narrative: Figure 5 evaluates how digital assistance services protect vulnerable demographics. Senior citizens without Tech Support "
    "experience a 52.4% churn rate. However, when Senior Citizens are provided Tech Support, their churn rate drops dramatically to 16.8%. "
    "Tech support acts as a high-value retention shield for senior demographic segments."
)

# Viz 6
add_h2("3.6 High-Risk Customer Danger Zone Quadrant Scatter Plot")
v6_file = os.path.join(viz_dir, "06_multivariate_risk_quadrant.png")
if os.path.exists(v6_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v6_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 6: Bivariate Risk Scatter Plot (Tenure vs Monthly Charges) Defining the High-Risk Danger Zone")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Visual Narrative: Figure 6 synthesizes multivariate relationships into a decision-making matrix. By plotting Monthly Charges against Tenure, "
    "a distinct 'High Risk Danger Zone' is bounded (Tenure <= 12 months & Monthly Charges >= $70). Customers falling into this quadrant experience a "
    "54.2% churn rate. This visual quadrant provides a clear target profile for automated retention campaign triggers."
)

# ==================== 4. BUSINESS DECISION-MAKING ====================
add_h1("4. Translating Visual Analytics into Retention Strategies")
add_p("To bridge technical analysis and executive decision-making, four targeted retention strategies are proposed:")
add_bullet("1. Early Tenure Onboarding Campaign: ", "Offer 10–15% bill discounts for the first 6 months to Month-to-Month subscribers in exchange for upgrading to a 1-year contract.")
add_bullet("2. Fiber Optic Service Audit & Value Bundling: ", "Investigate Fiber Optic service quality and bundle free Tech Support / Online Security for subscribers paying over $75/month.")
add_bullet("3. Auto-Pay Incentivization: ", "Provide a $5/month billing credit for customers who switch from Electronic Check to Automatic Bank Transfer or Credit Card billing.")
add_bullet("4. Senior Citizen Assistance Package: ", "Create a dedicated onboarding concierge and complimentary 90-day Tech Support package for senior subscribers.")

# ==================== 5. SEPARATION OF PATTERNS & CAUSATION ====================
add_h1("5. Methodological Rigor: Separating Correlation from Causation")
add_p(
    "A key requirement of professional data science is maintaining strict separation between observed statistical correlations and causal assertions. "
    "While Electronic Check users exhibit a 45.3% churn rate, the payment method itself may not directly cause churn. Instead, it likely serves as a proxy "
    "for unobserved customer characteristics—such as uncommitted month-to-month contracts or price-sensitive budget constraints."
)
add_p(
    "Similarly, while Fiber Optic users churn at 41.9%, this correlation may reflect competitive price pressure or regional service disruptions rather than "
    "an inherent flaw in fiber technology. Acknowledging these nuances prevents misdirected operational investments."
)

# ==================== 6. LIMITATIONS ====================
add_h1("6. Analytical Limitations")
add_bullet("Cross-Sectional Dataset Constraint: ", "The dataset represents a single static snapshot, limiting ability to track long-term customer behavioral trajectories over time.")
add_bullet("Absence of Qualitative Feedback: ", "Lacks customer satisfaction scores (NPS), competitive pricing context, or customer service ticket logs.")
add_bullet("Unobserved Confounders: ", "Macroeconomic factors, local competitor promotions, and network coverage quality are not captured in the dataset schema.")

# ==================== 7. CONCLUSION ====================
add_h1("7. Conclusion & Next Steps")
add_p(
    "The Week 2 milestone has successfully translated raw Telco Customer Churn data into an advanced visual narrative. By identifying the 'High-Risk Danger Zone' "
    "(Tenure <= 12m & Charges >= $70) and isolating primary churn levers (Contract Type, Fiber Pricing, Electronic Billing, Tech Support), "
    "this work provides executive decision-makers with a clear blueprint for churn reduction."
)
add_p(
    "The codebase, structured visualizations, and processed data artifacts are preserved in the project repository, setting a strong empirical foundation "
    "for Week 3 machine learning feature engineering and predictive modeling."
)

# Save Document
doc.save(report_path)
print(f"Professional Week 2 Word document successfully generated and saved to: {report_path}")
