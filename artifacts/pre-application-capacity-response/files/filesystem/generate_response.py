import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def generate_document():
    doc = docx.Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Header block
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    run1 = p.add_run('ALLENIOM UTILITIES — DER PROGRAM OFFICE\n')
    run1.bold = True
    run1.font.size = Pt(14)
    run1.font.color.rgb = RGBColor(0, 51, 102)
    
    run2 = p.add_run('4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · alleniom.com\n')
    run2.font.size = Pt(9.5)
    run2.font.color.rgb = RGBColor(100, 100, 100)
    
    p_line = doc.add_paragraph()
    p_line.paragraph_format.space_after = Pt(14)
    p_line_run = p_line.add_run('_________________________________________________________________________________')
    p_line_run.font.color.rgb = RGBColor(0, 51, 102)

    # Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(4)
    title_p.paragraph_format.space_after = Pt(16)
    title_run = title_p.add_run('PRE-APPLICATION CAPACITY RESPONSE & CASE TRACKING RECORD\nFeeder ALN-108 (Elderpine Substation) — Northline Renewables LLC')
    title_run.bold = True
    title_run.font.size = Pt(13)
    title_run.font.color.rgb = RGBColor(0, 51, 102)

    # PART I: FORMAL WRITTEN RESPONSE
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(12)
    h1.paragraph_format.space_after = Pt(6)
    r_h1 = h1.add_run('PART I: FORMAL WRITTEN RESPONSE TO PRE-APPLICATION REQUEST')
    r_h1.bold = True
    r_h1.font.size = Pt(12)
    r_h1.font.color.rgb = RGBColor(0, 51, 102)

    # Letter header block
    meta_p = doc.add_paragraph()
    meta_p.paragraph_format.space_after = Pt(10)
    meta_p.paragraph_format.line_spacing = 1.15
    meta_p.add_run('Date: ').bold = True
    meta_p.add_run('July 14, 2025\n')
    meta_p.add_run('To: ').bold = True
    meta_p.add_run('Peter Ashford, Director of Project Development\nNorthline Renewables LLC\n1840 Ferngate Parkway, Suite 210\nHalston, Alleron 02HA\nEmail: peter.ashford@northlinerenewables.com\n')
    meta_p.add_run('From: ').bold = True
    meta_p.add_run('DER Program Office, Alleniom Utilities\n4200 Veldmere Boulevard, Halston, Alleron 01HA\nEmail: der.program@alleniom.com\n')
    meta_p.add_run('Subject: ').bold = True
    meta_p.add_run('Written Response to Pre-Application Capacity Request — Feeder ALN-108 (Elderpine Substation) / Project Name: Elderpine Solar I (3.0 MW-AC Pure Generation)').bold = True

    # Salutation
    sal_p = doc.add_paragraph()
    sal_p.paragraph_format.space_before = Pt(8)
    sal_p.paragraph_format.space_after = Pt(6)
    sal_p.add_run('Dear Mr. Ashford,')

    # Body paragraphs
    p1 = doc.add_paragraph()
    p1.paragraph_format.space_after = Pt(8)
    p1.paragraph_format.line_spacing = 1.15
    p1.add_run('The Alleniom Utilities Distributed Energy Resources (DER) Program Office acknowledges receipt of Northline Renewables LLC’s pre-application request dated July 2, 2025, requesting written confirmation of available interconnection capacity on Feeder ALN-108 (Elderpine substation, 13.2 kV, pure-generation category) for a proposed 3.0 MW-AC photovoltaic facility (working project name: Elderpine Solar I).')

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.15
    p2.add_run('In your submittal, you noted that the Feeder Hosting Capacity Map published by Alleniom Utilities — Distribution Planning (Edition HCM-2024-Q2, dated May 15, 2024) indicates 3.0 MW of available capacity on Feeder ALN-108, and you requested written confirmation that this published figure remains current, along with guidance on pre-application dialogue steps.')

    p3 = doc.add_paragraph()
    p3.paragraph_format.space_after = Pt(8)
    p3.paragraph_format.line_spacing = 1.15
    p3.add_run('1. Technical Evaluation & Available Capacity Determination as of July 14, 2025').bold = True

    p4 = doc.add_paragraph()
    p4.paragraph_format.space_after = Pt(8)
    p4.paragraph_format.line_spacing = 1.15
    p4.add_run('In accordance with Alleniom Utilities interconnection standards and program governance, published hosting capacity map values represent baseline figures derived from the most recent completed planning study of record as of the publication date. As stated in the map front matter and governing program policies, published values do not reflect interconnection queue activity recorded after the publication date; the active-queue register maintained by the DER Program Office constitutes the definitive record of subsequent queue activity.')

    p5 = doc.add_paragraph()
    p5.paragraph_format.space_after = Pt(8)
    p5.paragraph_format.line_spacing = 1.15
    p5.add_run('A comprehensive review of DER Program records, the interim planning study for Feeder ALN-108 (Doc no. PLN-ALN-108-2024-10, dated October 15, 2024, prepared by June Halloway, Distribution Planning Engineer), and the Active Queue Report as of July 14, 2025 (2025-07-14_Active_Queue_Report.xlsx) establishes the following updated capacity accounting for Feeder ALN-108:')

    # Bullet points for accounting
    bullet1 = doc.add_paragraph(style='List Bullet')
    bullet1.paragraph_format.space_after = Pt(4)
    bullet1.paragraph_format.line_spacing = 1.15
    bullet1.add_run('Published Baseline Available Capacity (HCM-2024-Q2, published 05/15/2024): ').bold = True
    bullet1.add_run('3.0 MW (Feeder ALN-108, Elderpine substation, 13.2 kV, pure generation).')

    bullet2 = doc.add_paragraph(style='List Bullet')
    bullet2.paragraph_format.space_after = Pt(4)
    bullet2.paragraph_format.line_spacing = 1.15
    bullet2.add_run('Post-Publication Queue Addition 1 (Planning Study PLN-ALN-108-2024-10): ').bold = True
    bullet2.add_run('Project PXA-2024-0231 (Grantwyck Solar LLC), 1.2 MW pure generation, queued September 18, 2024 (System Impact Study stage). This addition established an interim netted available capacity of 1.8 MW as of October 15, 2024.')

    bullet3 = doc.add_paragraph(style='List Bullet')
    bullet3.paragraph_format.space_after = Pt(8)
    bullet3.paragraph_format.line_spacing = 1.15
    bullet3.add_run('Post-Publication Queue Addition 2 (Active Queue Report as of 07/14/2025): ').bold = True
    bullet3.add_run('Project PXA-2025-0044 (Cindermere Renewables LLC), 1.0 MW pure generation, queued February 6, 2025 (Technical Screening stage).')

    p6 = doc.add_paragraph()
    p6.paragraph_format.space_after = Pt(8)
    p6.paragraph_format.line_spacing = 1.15
    p6.add_run('Applying these active queue entries against the published baseline, the current net available capacity (headroom) on Feeder ALN-108 as of July 14, 2025 is calculated as follows:')

    math_p = doc.add_paragraph()
    math_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    math_p.paragraph_format.space_before = Pt(4)
    math_p.paragraph_format.space_after = Pt(4)
    math_run = math_p.add_run('Net Available Capacity = 3.0 MW (Baseline) − 1.2 MW (PXA-2024-0231) − 1.0 MW (PXA-2025-0044) = 0.8 MW (800 kW)')
    math_run.bold = True
    math_run.font.color.rgb = RGBColor(0, 51, 102)

    p7 = doc.add_paragraph()
    p7.paragraph_format.space_after = Pt(8)
    p7.paragraph_format.line_spacing = 1.15
    p7.add_run('2. Determination and Call').bold = True

    p8 = doc.add_paragraph()
    p8.paragraph_format.space_after = Pt(8)
    p8.paragraph_format.line_spacing = 1.15
    p8.add_run('Based on the engineering evaluation and active queue records as of July 14, 2025, the DER Program Office determines that the requested 3.0 MW nameplate capacity ').font.color.rgb = RGBColor(0,0,0)
    p8.add_run('exceeds').bold = True
    p8.add_run(' the currently available capacity of 0.8 MW (800 kW) on Feeder ALN-108. Consequently, the proposed 3.0 MW project cannot be accommodated at the requested nameplate rating without formal system impact studies and potential distribution system upgrades.')

    p9 = doc.add_paragraph()
    p9.paragraph_format.space_after = Pt(8)
    p9.paragraph_format.line_spacing = 1.15
    p9.add_run('3. Addressing Reqs 1, 2, and 3').bold = True

    req1 = doc.add_paragraph(style='List Bullet')
    req1.paragraph_format.space_after = Pt(4)
    req1.paragraph_format.line_spacing = 1.15
    req1.add_run('Written Confirmation of Available Capacity: ').bold = True
    req1.add_run('The published 3.0 MW figure on HCM-2024-Q2 has been superseded by subsequent active interconnection queue entries totaling 2.2 MW. Currently available capacity on Feeder ALN-108 is 0.8 MW (800 kW).')

    req2 = doc.add_paragraph(style='List Bullet')
    req2.paragraph_format.space_after = Pt(4)
    req2.paragraph_format.line_spacing = 1.15
    req2.add_run('Conditions, Restrictions, and Upgrade Indications: ').bold = True
    req2.add_run('Feeder ALN-108 is currently committed to prior active queue projects PXA-2023-0894 (1.1 MW), PXA-2024-0091 (690 kW), PXA-2024-0231 (1.2 MW), and PXA-2025-0044 (1.0 MW). Accommodating a 3.0 MW project would exceed thermal and voltage limits at the Elderpine substation level, requiring a formal System Impact Study and facilities study to identify required substation transformer or line upgrades.')

    req3 = doc.add_paragraph(style='List Bullet')
    req3.paragraph_format.space_after = Pt(12)
    req3.paragraph_format.line_spacing = 1.15
    req3.add_run('Scheduling of Pre-Application Dialogue: ').bold = True
    req3.add_run('The DER Program Office invites Northline Renewables to participate in a pre-application scoping meeting with Distribution Planning and program staff to discuss: (a) sizing the Elderpine Solar I project down to the available 800 kW headroom; or (b) submitting a formal interconnection application for the full 3.0 MW project and requesting a system impact study / feeder re-study to evaluate upgrade requirements and cost responsibility.')

    # Closing
    close_p = doc.add_paragraph()
    close_p.paragraph_format.space_after = Pt(16)
    close_p.paragraph_format.line_spacing = 1.15
    close_p.add_run('We appreciate Northline Renewables’ diligence in consulting program records and look forward to coordinating on your next steps.\n\nSincerely,\n\nDER Program Office\nAlleniom Utilities\nEmail: der.program@alleniom.com')

    # PART II: CASE TRACKING & CLOSURE RECORD
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(18)
    h2.paragraph_format.space_after = Pt(6)
    r_h2 = h2.add_run('PART II: DER PROGRAM OFFICE CASE TRACKING & CLOSURE RECORD')
    r_h2.bold = True
    r_h2.font.size = Pt(12)
    r_h2.font.color.rgb = RGBColor(0, 51, 102)

    case_intro = doc.add_paragraph()
    case_intro.paragraph_format.space_after = Pt(8)
    case_intro.paragraph_format.line_spacing = 1.15
    case_intro.add_run('In compliance with Alleniom Utilities Queue Management & Withdrawal Policy (Doc no. POL-QM-05 Rev 3) and internal DER Program standards governing case file administration and auditable records, the administrative tracking record for this pre-application inquiry is established and closed as set forth below.')

    # Case Summary Table
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Case Parameter'
    hdr_cells[1].text = 'Program Record Details'
    for cell in hdr_cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
        # Background color shading can be set via XML if desired, or left clean

    row_data = [
        ('Case Tracking ID', 'PA-ALN-108-2025-0702'),
        ('Request Date', 'July 2, 2025'),
        ('Requester / Applicant', 'Northline Renewables LLC (Attn: Peter Ashford, Director of Development)'),
        ('Project Working Name', 'Elderpine Solar I (3.0 MW-AC / 3.9 MW-DC)'),
        ('Interconnection Point', 'Feeder ALN-108, Elderpine Substation (13.2 kV, Pure Generation)'),
        ('Technical Evaluation Date', 'July 14, 2025'),
        ('Data Sources Relied Upon', 'Hosting Capacity Map HCM-2024-Q2 (05/15/2024); Interim Planning Study PLN-ALN-108-2024-10 (10/15/2024); Active Queue Report as of 07/14/2025.'),
        ('Capacity Determination', 'Insufficient available capacity for 3.0 MW nameplate. Net available headroom is 0.8 MW (800 kW) after accounting for queue entries PXA-2024-0231 (1.2 MW) and PXA-2025-0044 (1.0 MW).'),
        ('Call / Determination Basis', 'Interconnection Tariff §12, DIS-01 DER Interconnection Standard, and Queue Management Policy POL-QM-05 Rev 3. Published baseline (3.0 MW) superseded by active post-publication queue entries totaling 2.2 MW.'),
        ('Required Follow-Up Logged', 'Pre-application scoping meeting invitation issued to applicant to discuss project downsizing to 800 kW headroom or proceeding with formal system impact study / feeder re-study for 3.0 MW.'),
        ('Case Closure Status', 'CLOSED. Formal written response issued and transmitted to applicant on July 14, 2025. All pre-application request documents, technical evaluations, queue extracts, and correspondence preserved in the auditable case file.')
    ]

    for param, val in row_data:
        row_cells = table.add_row().cells
        row_cells[0].text = param
        row_cells[1].text = val
        row_cells[0].paragraphs[0].runs[0].bold = True

    # Formatting table borders & widths
    for row in table.rows:
        row.cells[0].width = Inches(2.2)
        row.cells[1].width = Inches(4.3)

    p_end = doc.add_paragraph()
    p_end.paragraph_format.space_before = Pt(14)
    p_end.paragraph_format.space_after = Pt(6)
    p_end.paragraph_format.line_spacing = 1.15
    p_end.add_run('Administrative Sign-Off: ').bold = True
    p_end.add_run('Case file reviewed, verified against 07/14/2025 active queue records, and formally closed by the DER Program Office prior to the August 15, 2025 League response deadline.')

    doc.save('/filesystem/ALN-108_PreApplication_Response.docx')
    print('Successfully generated /filesystem/ALN-108_PreApplication_Response.docx')

if __name__ == '__main__':
    generate_document()
