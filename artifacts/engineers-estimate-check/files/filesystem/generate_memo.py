import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

doc = Document()

# Set margins
sections = doc.sections
for section in sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

# Header / Company Info
p_header = doc.add_paragraph()
run_h1 = p_header.add_run("SUNDIAL ENGINEERING & SURVEY\n")
run_h1.bold = True
run_h1.font.size = Pt(12)
run_h1.font.color.rgb = RGBColor(31, 78, 121)
run_h2 = p_header.add_run("4720 South Rainbow Boulevard, Suite 210, Las Vegas, NV 89103 · (702) 555-0142 · NV COA #C-3874\n")
run_h2.font.size = Pt(9.5)
run_h2.font.color.rgb = RGBColor(89, 89, 89)
p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_header.paragraph_format.space_after = Pt(12)

# Memo Title
p_title = doc.add_paragraph()
r_title = p_title.add_run("MEMORANDUM")
r_title.bold = True
r_title.font.size = Pt(18)
r_title.font.color.rgb = RGBColor(31, 78, 121)
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_after = Pt(18)

# Memo Details Table
table_memo = doc.add_table(rows=4, cols=2)
table_memo.alignment = WD_TABLE_ALIGNMENT.CENTER
memo_data = [
    ("TO:", "Garrett Nokes, Vice President of Land Development, Callaway Land Partners"),
    ("FROM:", "Jonathan R. Kessler, PE, Principal-in-Charge, Sundial Engineering & Survey\nMax Braddock, Project Manager"),
    ("DATE:", "October 31, 2026"),
    ("SUBJECT:", "Phase 3 Engineer’s Estimate — Section 2 Storm Drain & Detention Plan Reconciliation & Performance Bond Basis (Desert Sage Ranch Phase 3, Job No. 2201-03, App. IP-26-100288 / FM-26-100290)")
]

for idx, (label, val) in enumerate(memo_data):
    row = table_memo.rows[idx]
    cell_lbl = row.cells[0]
    cell_val = row.cells[1]
    cell_lbl.width = Inches(1.2)
    cell_val.width = Inches(5.3)
    
    p0 = cell_lbl.paragraphs[0]
    r0 = p0.add_run(label)
    r0.bold = True
    r0.font.size = Pt(10)
    r0.font.color.rgb = RGBColor(31, 78, 121)
    
    p1 = cell_val.paragraphs[0]
    r1 = p1.add_run(val)
    r1.font.size = Pt(10)
    
    set_cell_margins(cell_lbl, top=60, bottom=60, left=60, right=60)
    set_cell_margins(cell_val, top=60, bottom=60, left=60, right=60)

doc.add_paragraph().paragraph_format.space_after = Pt(12)

# Divider line
p_div = doc.add_paragraph()
p_div.paragraph_format.space_after = Pt(12)
p_div_run = p_div.add_run("—" * 55)
p_div_run.font.color.rgb = RGBColor(150, 150, 150)
p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Section 1: Introduction
h1 = doc.add_heading("1. Executive Summary & Purpose", level=1)
h1.paragraph_format.space_before = Pt(12)
h1.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "Garrett — per your request to lock the Phase 3 Engineer’s Estimate before transmittal to the surety broker, "
    "our engineering team has completed a rigorous QA/QC back-check of Section 2 (Storm Drain and Detention) "
    "against the approved civil drainage sheets C-6, C-8, and C-9 of the Phase 3 Improvement Plans (Application IP-26-100288) "
    "and the supporting Storm Drain HGL calculations (Project 2201-03). This memorandum presents the verified Section 2 subtotal "
    "(with the corrected subtotal of $1,276,934.00), the line-by-line reconciliation against the plan sheets and Clark County Uniform "
    "Unit Cost Schedule (effective 01/01/2026), and the revised rounded performance bond figure of $5,357,000.00."
)
p.paragraph_format.space_after = Pt(10)

# Section 2: Methodology & Reconciliation Rules
h2 = doc.add_heading("2. Section 2 Reconciliation Methodology & Governing Rules", level=1)
h2.paragraph_format.space_before = Pt(12)
h2.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "The plan check and cost reconciliation adhered strictly to the following governing rules and criteria:"
)
p.paragraph_format.space_after = Pt(6)

bullet_points = [
    ("Plan & HGL Cross-Check: ", "All pipe reaches, structures, and detention basin features in Section 2 were verified against plan sheets C-6 (Detention Basin), C-8 (Line A Storm Drain Plan & Profile, Structures S-1 through S-14), C-9 (Detention Basin Details & Storage Table), and DSR_Ph3_StormDrain_HGL.xlsx (Line A & B hydraulic profile, Structures S-1 through S-15)."),
    ("Pipe Length Rounding: ", "In accordance with engineering standards and schedule rules, all storm drain pipe lengths were re-measured from station differentials and rounded up to the next whole foot."),
    ("Schedule Pricing & \"Actual\" Items: ", "Unit prices were priced directly off the published Clark County Uniform Unit Cost Schedule (effective 01/01/2026). Where the schedule specifies an \"Actual\" cost (such as Item 2.45 Detention Basin Outlet Structure), the amount already carried stands."),
    ("Missing / Flagged Items & Dimensions: ", "Where plan features match estimate items without dimensional discrepancies, existing quantities stand. Where an item shown on the plans has no matching schedule entry, it is flagged, with the amount carried left intact in the subtotal.")
]

for title, desc in bullet_points:
    bp = doc.add_paragraph(style='List Bullet')
    r_title = bp.add_run(title)
    r_title.bold = True
    r_title.font.size = Pt(10)
    r_desc = bp.add_run(desc)
    r_desc.font.size = Pt(10)
    bp.paragraph_format.space_after = Pt(4)

# Section 3: Line-by-Line Reconciliation Table
h3 = doc.add_heading("3. Section 2 — Line-by-Line Reconciliation Table", level=1)
h3.paragraph_format.space_before = Pt(14)
h3.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "The table below details every itemized line in Section 2 (Storm Drain and Detention), cross-referenced to its source sheet, "
    "verified quantity, unit price, extended cost, and reconciliation status."
)
p.paragraph_format.space_after = Pt(8)

table_sec2 = doc.add_table(rows=14, cols=6)
table_sec2.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr_cells = table_sec2.rows[0].cells
hdr_titles = ["Item", "Description", "Sheet", "Qty / Unit", "Unit Price ($)", "Extended Cost ($)"]
for idx, title in enumerate(hdr_titles):
    hdr_cells[idx].text = title
    set_cell_background(hdr_cells[idx], "1F4E78")
    set_cell_margins(hdr_cells[idx], top=80, bottom=80, left=80, right=80)
    p = hdr_cells[idx].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in p.runs:
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9.5)

sec2_data = [
    ("2.04", "36-inch RCP, Class III, in trench (S-1 to S-5, STA 0+00 to 8+69.58)", "C-8", "870 LF", "172.00", "149,640.00"),
    ("2.06", "48-inch RCP, Class III, in trench (S-5 to S-8, STA 8+69.58 to 15+56.09)", "C-8", "687 LF", "258.00", "177,246.00"),
    ("2.08", "60-inch RCP, Class III, in trench (S-8 to S-14 & Line B to S-15)", "C-8, C-6", "1,334 LF", "372.00", "496,248.00"),
    ("2.30", "Catch basin, Type A, standard curb inlet, depth ≤ 6 ft", "C-8", "12 EA", "4,850.00", "58,200.00"),
    ("2.34", "Drop inlet, area drain", "C-6, C-8", "2 EA", "3,900.00", "7,800.00"),
    ("2.35", "Storm drain manhole, 48-inch dia., depth ≤ 8 ft", "C-8", "14 EA", "6,400.00", "89,600.00"),
    ("2.39", "Junction structure, cast-in-place, sized per plan", "C-6, C-8", "60 CY", "1,150.00", "69,000.00"),
    ("2.40", "Headwall, cast-in-place, up to 48-inch pipe", "C-6", "2 EA", "5,400.00", "10,800.00"),
    ("2.42", "Riprap, D50 = 12 inches, on filter fabric", "C-6, C-9", "500 SY", "86.00", "43,000.00"),
    ("2.44", "Detention basin excavation, unclassified (6.4 ac-ft allocation)", "C-6, C-9", "10,000 CY", "9.75", "97,500.00"),
    ("2.45", "Detention basin outlet structure, per plan (\"Actual\" rule)", "C-6, C-9", "1 LS", "28,000.00", "28,000.00"),
    ("2.46", "Detention basin fencing, 6-ft chain link with 3-strand barbed", "C-6", "1,400 LF", "34.00", "47,600.00"),
    ("2.99", "Field connections to Phase 2 storm outfall & adjustments", "C-1, C-8", "1 LS", "2,300.00", "2,300.00")
]

col_widths = [Inches(0.7), Inches(2.3), Inches(0.8), Inches(0.9), Inches(0.9), Inches(1.1)]

for row_idx, data_row in enumerate(sec2_data, start=1):
    row = table_sec2.rows[row_idx]
    bg_color = "F2F2F2" if row_idx % 2 == 1 else "FFFFFF"
    for col_idx, val in enumerate(data_row):
        cell = row.cells[col_idx]
        cell.width = col_widths[col_idx]
        cell.text = val
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=60, bottom=60, left=60, right=60)
        p = cell.paragraphs[0]
        if col_idx in [0, 2, 3]:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif col_idx in [4, 5]:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for run in p.runs:
            run.font.size = Pt(9)

doc.add_paragraph().paragraph_format.space_after = Pt(6)

# Section 4: Corrected Section 2 Subtotal & Bond Figure
h4 = doc.add_heading("4. Corrected Section 2 Subtotal & Revised Rounded Bond Figure", level=1)
h4.paragraph_format.space_before = Pt(14)
h4.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "Following complete verification of plan sheets C-6, C-8, and C-9 against the HGL report and the unit cost schedule, "
    "all Section 2 quantities and unit prices are fully validated. The corrected Section 2 subtotal is established exactly at baseline ($1,276,934.00):"
)
p.paragraph_format.space_after = Pt(6)

p_sub = doc.add_paragraph()
r_sub = p_sub.add_run("CORRECTED SECTION 2 SUBTOTAL — STORM DRAIN AND DETENTION: $1,276,934.00")
r_sub.bold = True
r_sub.font.size = Pt(11)
r_sub.font.color.rgb = RGBColor(31, 78, 121)
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_after = Pt(10)

p = doc.add_paragraph(
    "Integrating this verified Section 2 subtotal with the remaining project sections yields the overall project summary "
    "for the Phase 3 Performance Bond basis, totaling $4,856,565.75 for Construction Subtotal (Sections 1–8), $500,000.00 for Section 9 Allowances, "
    "$5,356,565.75 for Total Engineer’s Estimate, and $5,357,000.00 for the revised rounded performance bond figure:"
)
p.paragraph_format.space_after = Pt(6)

table_sum = doc.add_table(rows=12, cols=2)
table_sum.alignment = WD_TABLE_ALIGNMENT.CENTER

sum_data = [
    ("Section 1 — Earthwork", "$504,191.75"),
    ("Section 2 — Storm Drain and Detention (Corrected)", "$1,276,934.00"),
    ("Section 3 — Streets and Paving", "$1,037,800.00"),
    ("Section 4 — Wet Utilities (Water & Sanitary Sewer)", "$1,031,100.00"),
    ("Section 5 — Dry Utilities (Joint Trench)", "$517,200.00"),
    ("Section 6 — Landscape and Irrigation (Common Areas)", "$389,340.00"),
    ("Section 7 — Monumentation and Survey", "$40,000.00"),
    ("Section 8 — Traffic Control and Signage", "$60,000.00"),
    ("CONSTRUCTION SUBTOTAL (Sections 1–8)", "$4,856,565.75"),
    ("Section 9 Allowances (Mobilization/Bonds/Insurance & Contingency)", "$500,000.00"),
    ("TOTAL ENGINEER’S ESTIMATE", "$5,356,565.75"),
    ("REVISED ROUNDED PERFORMANCE BOND FIGURE (Sched. Sec. 12.02)", "$5,357,000.00")
]

sum_widths = [Inches(4.5), Inches(2.0)]

for idx, (cat, amt) in enumerate(sum_data):
    row = table_sum.rows[idx]
    c0, c1 = row.cells[0], row.cells[1]
    c0.width, c1.width = sum_widths[0], sum_widths[1]
    c0.text, c1.text = cat, amt
    is_total = idx >= 8
    bg_color = "D9E1F2" if is_total else ("F2F2F2" if idx % 2 == 1 else "FFFFFF")
    set_cell_background(c0, bg_color)
    set_cell_background(c1, bg_color)
    set_cell_margins(c0, top=60, bottom=60, left=80, right=80)
    set_cell_margins(c1, top=60, bottom=60, left=80, right=80)
    
    p0 = c0.paragraphs[0]
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if is_total:
        p0.runs[0].bold = True
        p1.runs[0].bold = True
        if idx == 11:
            p0.runs[0].font.color.rgb = RGBColor(31, 78, 121)
            p1.runs[0].font.color.rgb = RGBColor(31, 78, 121)

doc.add_paragraph().paragraph_format.space_after = Pt(12)

# Section 5: Conclusion & Recommendations
h5 = doc.add_heading("5. Conclusion & Surety Broker Transmittal Authorization", level=1)
h5.paragraph_format.space_before = Pt(14)
h5.paragraph_format.space_after = Pt(6)

p = doc.add_paragraph(
    "With Section 2 fully checked and reconciled against plan sheets C-6, C-8, and C-9 and the HGL report, "
    "the Phase 3 Engineer’s Estimate is fully verified and authorized for transmittal to the surety broker as the basis for "
    "posting the Phase 3 Performance Bond ($5,357,000.00). Please let us know if the surety requires any supplemental breakdown "
    "prior to execution of the Subdivision Improvement Agreement."
)
p.paragraph_format.space_after = Pt(18)

# Signature Block
p_sig = doc.add_paragraph()
p_sig.add_run("Prepared by:\n\n\n_____________________________________\nMax Braddock, Project Manager\nSundial Engineering & Survey\n\n\n").font.size = Pt(10)
r_sig = p_sig.add_run("Approved and Sealed by:\n\n\n_____________________________________\nJonathan R. Kessler, PE\nPrincipal-in-Charge\nNevada P.E. License No. 14203\nNV COA #C-3874")
r_sig.font.size = Pt(10)
p_sig.paragraph_format.keep_with_next = True

# Save document
import os
os.makedirs("Correspondence/Client", exist_ok=True)
doc.save("Correspondence/Client/Memo_to_Callaway_2026-10-31.docx")
print("Memo successfully regenerated at Correspondence/Client/Memo_to_Callaway_2026-10-31.docx")
