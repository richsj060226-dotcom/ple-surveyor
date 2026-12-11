import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_resolution_note():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
    # Styling helpers
    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 78, 121) # Navy
        p.paragraph_format.space_after = Pt(4)
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(12)
        run.font.italic = True
        run.font.color.rgb = RGBColor(89, 89, 89)
        p.paragraph_format.space_after = Pt(18)
        return p

    def add_heading_1(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 78, 121)
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(89, 89, 89)
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        return p

    def add_body(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.name = 'Calibri'
            r_bold.font.size = Pt(11)
            r_bold.font.bold = True
            r_bold.font.color.rgb = RGBColor(51, 51, 51)
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(51, 51, 51)
        return p

    def add_callout(text, bold_prefix=None):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.5)
        
        # Shading and borders for callout box
        shading = parse_xml(r'<w:shd {} w:fill="F2F4F7"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shading)
        
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(r'''
            <w:tcBorders {} >
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="1F4E79"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        '''.format(nsdecls('w')))
        tcPr.append(borders)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.left_indent = Inches(0.1)
        p.paragraph_format.right_indent = Inches(0.1)
        
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.font.name = 'Calibri'
            rb.font.size = Pt(11)
            rb.font.bold = True
            rb.font.color.rgb = RGBColor(31, 78, 121)
        
        r = p.add_run(text)
        r.font.name = 'Calibri'
        r.font.size = Pt(11)
        r.font.italic = True
        r.font.color.rgb = RGBColor(51, 51, 51)
        
        # Add spacing paragraph after table
        sp = doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(6)

    # --- Header block ---
    add_title("RESOLUTION BASIS SETTLEMENT NOTE")
    add_subtitle("Ocotillo Additive Structures WUI Project — Peer-Review Checklist Item 4")
    
    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("TO:", "Marguerite Falk, PE (Technical Director & Reviewing Engineer)"),
        ("FROM:", "Gordon Selby, PE (Principal Engineer, The CFD ME)"),
        ("DATE:", "October 9, 2025"),
        ("PROJECT:", "CFDME-2025-041 | Ocotillo WUI Wildfire Analysis"),
        ("DELIVERABLE:", "Phase 1 Report rev B (/Projects/CFDME-2025-041_Ocotillo_WUI/Reports/)")
    ]
    for idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(1.5)
        c1.width = Inches(5.0)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.font.bold = True
        r0.font.size = Pt(10)
        r0.font.color.rgb = RGBColor(31, 78, 121)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.size = Pt(10)
        p0.paragraph_format.space_after = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # --- Section 1 ---
    add_heading_1("1. Executive Summary & Settlement Status")
    add_body("This memorandum establishes the definitive resolution basis for the Phase 1 Large-Eddy Simulation (LES) wildfire model executed under project CFDME-2025-041. It directly addresses Item 4 on the Ocotillo peer-review checklist ('Resolution basis: D*/dx and Pope resolved-TKER stated in Verification body...'), which is currently held open by Reviewing Engineer Marguerite Falk, PE.")
    
    add_callout(
        "Status Summary: Technical compliance is fully established and robust. Both the plume resolution index (D*/dx = 7.5) and Pope's resolved-TKE fraction (84%) comfortably satisfy the firm's QA Verification Standard rev 3. No engineering decision, waiver, or new simulation run is required from Marguerite. However, the item cannot be signed off in its current state because the resolution evidence is located in Appendix C rather than Section 6 of the report body, and the report body currently contains an improper three-grid Grid Convergence Index (GCI) table. Relocating the resolution data to Section 6 and removing the GCI table will fully settle Item 4.",
        "REVIEWER SETTLEMENT NOTE: "
    )

    # --- Section 2 ---
    add_heading_1("2. Plume Resolution Index, Cell Size, and Length Scale")
    add_body("The LES wildfire analysis rests on the fine-grid sub-domain solution of the 30.1 MW fire front. The governing numerical and physical scales behind the resolution index are as follows:")
    add_body("The total heat release rate applied for the 3.0 m advancing fire front segment is Q = 30.1 MW (30.1 × 10⁶ W), derived from Rothermel rate of spread (0.9 m/s) and Byram fireline intensity (10,040 kW/m) under the Sonoran buffelgrass fuel model (Report §3.3).", "• Fire Heat Release Rate (Q): ")
    add_body("The buoyancy-driven characteristic plume diameter computed per the standard non-dimensionalisation formula D* = [ Q / (ρ_∞ c_p T_∞ √g) ]^(2/5) evaluated at standard International Standard Atmosphere (ISA) baseline constants (ρ_∞ = 1.204 kg/m³, c_p = 1005 J/(kg·K), T_∞ = 293.15 K, g = 9.81 m/s²) is D* = 3.76 m (exact: 3.742 m).", "• Characteristic Plume Length Scale (D*): ")
    add_body("The background cell edge length in the buoyancy-dominated fire and plume region on the retained reporting mesh is dx = 0.5 m (note: the fire-source refinement cylinder carries two additional snappy refinement levels above background, making the local resolution finer still).", "• Fine Grid Cell Size (dx): ")
    add_body("The plume resolution index is D*/dx = 3.76 m / 0.5 m = 7.52, reported as 7.5.", "• Plume Resolution Index (D*/dx): ")
    add_body("Firm QA Verification Standard rev 3 §5.1 mandates that the plume resolution index fall strictly within the required band [5, 10]. Values below 5 inadequately capture buoyancy-driven dynamics, while values above 10 incur excessive computational cost without fidelity gains. At 7.5, the fine grid securely and optimally meets the firm's required band.", "• Band Compliance: ")

    # --- Section 3 ---
    add_heading_1("3. Resolution Acceptance Basis & Reviewer Action")
    add_body("Per CFDME QA Verification Standard rev 3 Section 5, LES resolution acceptance rests on dual criteria, both of which are preferred and either of which is fully sufficient. For project CFDME-2025-041, both criteria are quantitatively satisfied:")
    add_body("Plume resolution index D*/dx = 7.5, satisfying the §5.1 requirement of falling within the [5, 10] band.", "1. Plume Resolution Index Criterion (§5.1): ")
    add_body("Pope resolved-TKE fraction k_res / (k_res + k_sgs) = 84% (0.84), satisfying the §5.2 requirement of being ≥ 80% for a well-resolved LES.", "2. Pope Resolved-TKE Criterion (§5.2): ")
    
    add_body("Because both governing verification criteria are fully met by numerical evidence, no engineering decision, special assumption, or review waiver is required from Marguerite. The numerical basis is complete and standard.")

    # --- Section 4 ---
    add_heading_1("4. Resolved-Energy Figure Location & Buoyancy Domain Verification")
    add_body("To ensure the Pope resolved-TKE figure (84%) is physically meaningful and rigorous, QA Verification Standard rev 3 §5.2 requires that point probes be located within the buoyancy-dominated flow region (not on the periphery of the domain) and sampled over a statistically converged time window (10+ puffing cycles).")
    add_body("The reported resolved-TKE figure of 84% was sampled directly on the plume centreline probe located at z = 0.75·D* (2.82 m) above the fire source top surface, well within the buoyancy-dominated plume core. The sampling interval covered t ≥ 8.0 s to t = 40.0 s (encompassing over 25 complete puffing cycles at the established 0.87 Hz puffing frequency). Thus, the resolved-energy figure precisely represents the core buoyancy-driven regime described by the index.")

    # --- Section 5 ---
    add_heading_1("5. Ambient Meteorological Values & Desert Site Sensitivity Analysis")
    add_body("The plume characteristic length scale D* and its derived resolution index are computed using standard ISA baseline ambient values (T_∞ = 293.15 K [20 °C], ρ_∞ = 1.204 kg/m³). However, the actual Avra Valley WUI site design envelope (Report §5.1) experiences extreme daytime summer conditions with ambient temperatures ranging from 35 °C to 42 °C (308.15 K to 315.15 K) and relative humidity of 10%–25%.")
    add_body("A reviewer might question whether evaluating D* at ISA baseline constants misrepresents actual site performance. Applying the ideal gas law (P = ρ_∞ R T_∞) demonstrates that the product of ambient density and absolute temperature is invariant for a given atmospheric pressure (ρ_∞ T_∞ = P/R = constant).")
    add_body("Because D* depends on ρ_∞ and T_∞ strictly through their product in the denominator [ ρ_∞ c_p T_∞ = c_p (P/R) ], the characteristic length scale D* is mathematically invariant with ambient temperature. Specifically, re-evaluating D* at the site maximum design temperature of 42 °C (315.15 K, where ρ_drop yields ~1.127 kg/m³) yields D* = 3.74 m — an imperceptible change of less than 0.7%, resulting in an identical plume resolution index of D*/dx = 7.5. Therefore, site meteorological conditions have zero discernible impact on model resolution.")

    # --- Section 6 ---
    add_heading_1("6. Checklist Item 4 Closure Status & Corrective Action Plan")
    add_body("Item 4 on the peer-review checklist currently stands as OPEN. The evaluation results are summarized below:")
    
    add_body("Item 4 cannot be closed in its current state as-is, not due to any technical deficiency in the mesh or resolution (which fully pass), but due to a documentation non-compliance under QA Verification Standard rev 3 Section 6.", "• Closure Status: ")
    add_body("QA Verification Standard rev 3 §6 explicitly prohibits Grid Convergence Index (GCI) reporting for LES (because LES does not converge to a unique grid-independent limit under refinement in the RANS sense). Furthermore, §6 mandates that all key LES resolution parameters (Q, D*, dx, D*/dx, and Pope resolved-TKE fraction) must appear directly in the Verification section of the report body, and explicitly states: 'Placement of any of these values in an appendix, with only a cross-reference in the Verification section, does not satisfy this standard.'", "• Root Cause of Open Item: ")
    add_body("In Draft Rev B, Section 6 (Verification) contains a three-grid table comparing coarse, medium, and fine grids (which functions as a GCI/grid-comparison study), while the definitive LES resolution metrics (D* = 3.76 m, D*/dx = 7.5, Pope 84%) are relegated to Appendix C.", "• Current Defect in Report Rev B: ")
    add_body("To settle and close Item 4 prior to sign-off, Gordon Selby, PE will execute the following document revision (Rev C / pre-release fix):\n"
             "1. Relocate the resolution metrics table and narrative text currently in Appendix C directly into Section 6 (Verification) of the report body.\n"
             "2. Remove the three-grid comparison table from Section 6 and re-label or relegate it strictly as an appendix sensitivity study in Appendix C (without GCI calculations), in full compliance with QA Verification Standard rev 3 §6.\n"
             "3. Resubmit the report section to Marguerite Falk, PE for immediate sign-off on Checklist Item 4.", "• Action Required for Closure: ")

    # Save document
    output_path = "/filesystem/CFDME-2025-041_resolution_note_revA.docx"
    doc.save(output_path)
    print(f"Successfully generated: {output_path}")

if __name__ == "__main__":
    create_resolution_note()
