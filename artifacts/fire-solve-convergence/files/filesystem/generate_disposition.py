import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def create_disposition_document():
    doc = docx.Document()

    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Color palette
    PRIMARY_COLOR = RGBColor(0, 51, 102)     # Deep Navy
    SECONDARY_COLOR = RGBColor(90, 107, 124) # Slate Grey
    TEXT_COLOR = RGBColor(34, 34, 34)        # Charcoal

    # Helper function for headings
    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = PRIMARY_COLOR
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = SECONDARY_COLOR
        return p

    def add_body_p(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = 'Calibri'
            r_pre.font.size = Pt(11)
            r_pre.font.bold = True
            r_pre.font.color.rgb = TEXT_COLOR
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        run.font.color.rgb = TEXT_COLOR
        return p

    # --- LETTERHEAD ---
    p_lh1 = doc.add_paragraph()
    p_lh1.paragraph_format.space_after = Pt(0)
    p_lh1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_lh1 = p_lh1.add_run("THE CFD ME")
    r_lh1.font.name = 'Calibri'
    r_lh1.font.size = Pt(20)
    r_lh1.font.bold = True
    r_lh1.font.color.rgb = PRIMARY_COLOR

    p_lh2 = doc.add_paragraph()
    p_lh2.paragraph_format.space_after = Pt(12)
    p_lh2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_lh2 = p_lh2.add_run("4820 E River Rd, Suite 220, Tucson, AZ 85718 | +1 (520) 555-0142 | www.thecfdme.com")
    r_lh2.font.name = 'Calibri'
    r_lh2.font.size = Pt(9.5)
    r_lh2.font.color.rgb = SECONDARY_COLOR

    # Horizontal Rule
    p_hr = doc.add_paragraph()
    p_hr.paragraph_format.space_after = Pt(12)
    p_hr_border = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '12')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '003366')
    p_hr_border.append(bottom)
    p_hr._p.get_or_add_pPr().append(p_hr_border)

    # --- TITLE & METADATA BLOCK ---
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(8)
    p_title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("TECHNICAL DISPOSITION: THIRD STEADY-SOLVE ATTEMPT AND AUTHORIZED TRANSIENT RUN SETUP")
    r_title.font.name = 'Calibri'
    r_title.font.size = Pt(14)
    r_title.font.bold = True
    r_title.font.color.rgb = PRIMARY_COLOR

    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Project Name & Number:", "Ocotillo WUI Wildfire, Phase 1 (CFDME-2025-041)"),
        ("Client:", "Ocotillo Additive Structures"),
        ("Date:", "10/10/2025"),
        ("Originating Engineer:", "Renata Ellsworth, CFD Engineer"),
        ("Reviewing Engineer:", "Marguerite Falk, PE (Technical Director, AZ PE #42798)")
    ]
    for i, (label, val) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.text = label
        c1.text = val
        c0.paragraphs[0].runs[0].font.bold = True
        c0.paragraphs[0].runs[0].font.name = 'Calibri'
        c0.paragraphs[0].runs[0].font.size = Pt(10)
        c1.paragraphs[0].runs[0].font.name = 'Calibri'
        c1.paragraphs[0].runs[0].font.size = Pt(10)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # --- SECTION 1 ---
    add_heading_1("1. Executive Summary & Review Context")
    add_body_p("This technical disposition provides the formal engineering evaluation of the third steady-solve attempt (SLURM Job 41304, performed by Mulshi Simulation Labs on 10/09/2025) for the Ocotillo desert-fire scoping model (CFDME-2025-041). It establishes the precise residual plateau observed in that run, compares the probe-extracted frequencies against firm theoretical plume dynamics, evaluates the non-existence of a steady solution for this buoyant reacting flow, and sets forth the fully compliant transient solution parameters authorized for the fourth attempt and full matrix execution.")
    add_body_p("All numerical values are reported in SI units. Simulated times are reported in seconds to two decimals, wall-clock durations in hours and minutes, frequencies and periods to two decimals, and time-control write intervals to four decimal places. This document serves as the mandatory technical gateway prior to initiating production transient runs under SOW Section 3.1.")

    # --- SECTION 2 ---
    add_heading_1("2. Disposition on Third Steady-Solve Attempt (Attempt 3)")
    add_body_p("The third steady-solve attempt (log.solve_20251009_attempt3.txt) was executed by Mulshi on 64 cores over a wall-clock duration of 6 hours 41 minutes (6h 41m). The solver was invoked using a pseudo-transient SIMPLE outer-loop formulation with under-relaxation and residual tracking on the fine mesh (11,196,000 cells).")

    add_heading_2("2.1 Residual Plateau Analysis")
    add_body_p("As solver iterations progressed past iteration 400, the solution entered a pronounced convergence stall rather than converging to a steady fixed point. Specifically: ", bold_prefix="Observation: ")
    add_body_p("• Velocity components (Ux, Uy, Uz) initial residuals entered a stable periodic plateau oscillating in the band 3.00 × 10⁻⁴ to 8.00 × 10⁻⁴ (specifically fluctuating between 3.24 × 10⁻⁴ and 7.68 × 10⁻⁴).")
    add_body_p("• Pressure (p) initial residuals entered a stable periodic plateau oscillating in the band 2.00 × 10⁻⁵ to 3.00 × 10⁻⁵ (specifically fluctuating between 2.02 × 10⁻⁵ and 2.83 × 10⁻⁵).")

    add_heading_2("2.2 Plume Frequency, Period, and Probe Correlation")
    add_body_p("Under the firm's governing Modeling Standards Fire rev 4, buoyant fire plumes are inherently unsteady. The characteristic puffing frequency f of a thermal plume is governed by the empirical Cetegen–Ahmed relationship for a fire diameter D = 3.00 m:")
    add_body_p("f = 1.5 · D⁻¹/² = 1.5 · (3.00 m)⁻¹/² = 0.87 Hz  (specifically 0.866 Hz)")
    add_body_p("The corresponding theoretical plume puffing period T is:")
    add_body_p("T = 1 / f = 1.15 s  (specifically 1.154 s)")
    add_body_p("Centreline probes placed at z = 0.75 D* above the source top surface in Attempt 3 (and corroborating three-grid study outputs) recorded temperature (T) and vertical velocity (Uz) oscillations matching this exact frequency (0.87 Hz) and period (1.15 s), with peak-to-peak amplitudes of ~40.00 K and ~2.40 m/s respectively. The percentage difference between the probe-extracted frequency/period and the firm theoretical puffing model is less than 1.00% (< 1.00%), confirming that the residual plateau represents physical plume dynamics rather than numerical divergence.")

    add_heading_2("2.3 Non-Existence of a Steady Solution")
    add_body_p("A steady solution does not exist for this problem. The buoyancy-driven limit cycle (thermal plume shedding / puffing mode) is an inherent hydrodynamic instability of a 3.00 m reacting fire plume in crossflow. Forcing a steady-state RANS or pseudo-transient SIMPLE solver creates a limit-cycle trap where residuals oscillate indefinitely within the plateaus noted above. Attempting to force convergence by tightening tolerances results in solver stalling or floating-point exceptions.")

    add_heading_2("2.4 Standards Conformance and Non-Conforming Items")
    add_body_p("The delivered case setup bundle (OAS_case_setup_from_DWA.txt and Attempt 3 execution) severely violates firm modeling standards across multiple categories:", bold_prefix="Conformance Evaluation: ")
    add_body_p("1. Wrong Solver Package: The delivered setup employed rhoSimpleFoam / pseudo-transient SIMPLE rather than the mandatory fireFoam transient LES solver required by Modeling Standards Fire rev 4 §3.")
    add_body_p("2. Wrong Turbulence Closure: The delivered setup utilized RANS k-omega SST instead of Large Eddy Simulation (Dynamic Smagorinsky or WALE SGS model).")
    add_body_p("3. Wrong Thermodynamic Reference Properties: The case inherited high-altitude Dry Wash Aerospace freestream conditions (reference pressure p_inf = 26,500.00 Pa, temperature T_inf = 223.00 K, density rho_inf = 0.40 kg/m³) rather than Ocotillo desert site conditions (ambient temperature T_inf = 293.15 K, density rho_inf = 1.204 kg/m³).")
    add_body_p("4. Missing Combustion and Radiation: The delivered setup contained zero combustion modeling (EDC) and zero radiation participation (fvDOM), treating the fire source as a non-reacting aerodynamic obstruction.")
    add_body_p("Non-Conforming Item: The entire delivered case configuration bundle (Dry Wash parent template) is non-conforming and is hereby rejected.")

    # --- SECTION 3 ---
    add_heading_1("3. Authorized Transient Run Configuration")
    add_body_p("To replace Mulshi's non-conforming steady attempt, the fourth run is authorized as a fully compliant transient Large Eddy Simulation (LES) using fireFoam under firm reference standards.")

    add_heading_2("3.1 Mesh Identification and Verification Scope")
    add_body_p("The authorized runs shall execute on the fine mesh (OAS-WUI-01_revC, background dx = 0.50 m, total cell count = 11,196,000 cells). Verification scope per CFDME_QA_Verification_Standard_rev3 §5–§6:")
    add_body_p("• Covered by Verification: LES resolution index D*/dx = 3.76 m / 0.50 m = 7.52 (within required 5.00–10.00 band); Pope resolved-TKE fraction k_res / (k_res + k_sgs) = 0.84 (84.00%, exceeding the 80.00% minimum); and checkMesh topological/geometric quality (max non-orthogonality 45.30°, max skewness 1.517).")
    add_body_p("• Not Covered by Verification: Combustion reaction kinetics validation and radiation ray-tracing model form validation against specific flame enclosure data (covered separately by Red Butte E119 test report and Ironwood certification memo, but outside this grid study).")

    add_heading_2("3.2 Carried-Forward Settings and Inlet Defining Parameters")
    add_body_p("The authorized transient case carries forward the validated fine geometry of record (OAS-WUI-01_revC) and structured background/refinement mesh. Boundary conditions utilize the atmospheric boundary layer velocity profile (atmBoundaryLayerInletVelocity) matching the site meteorological envelope for Avra Valley, configured for the matrix wind directions (240.00° and 270.00°) and wind speeds (5.00 m/s, 8.00 m/s, and 12.00 m/s).")

    add_heading_2("3.3 Time-Control Block and ControlDict Comparison")
    add_body_p("The authorized time-control block is governed by firm reference dictionary fireFoam_transient_controlDict.txt and Modeling Standards Fire rev 4 §4. It enforces the largest write interval and shortest end time allowed by firm standards (endTime = 23.00 s, covering 20 puffing cycles after initial transient clearing, with writeInterval = 0.0460 s capturing ≥ 25 samples per puffing period).")

    # Comparison Table
    ctrl_table = doc.add_table(rows=13, cols=3)
    ctrl_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header row
    hdr_cells = ctrl_table.rows[0].cells
    hdr_cells[0].text = "ControlDict Parameter"
    hdr_cells[1].text = "Authorized Transient Run"
    hdr_cells[2].text = "Mulshi Delivered (Attempt 3)"
    for cell in hdr_cells:
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.name = 'Calibri'
                r.font.size = Pt(10)
                r.font.color.rgb = PRIMARY_COLOR

    ctrl_data = [
        ("application", "fireFoam", "fireFoam (SIMPLE override)"),
        ("startFrom", "latestTime", "startTime"),
        ("startTime", "0.00 s", "0.00 s"),
        ("stopAt", "endTime", "endTime"),
        ("endTime", "23.00 s", "2000 (iterations)"),
        ("deltaT", "0.001 s (adaptive)", "0.01 s (fixed)"),
        ("adjustTimeStep", "yes", "no"),
        ("maxCo", "0.90", "Not specified"),
        ("maxDeltaT", "0.01 s", "Not specified"),
        ("writeControl", "adjustableRunTime", "timeStep"),
        ("writeInterval", "0.0460 s", "100 (iterations)"),
        ("writePrecision", "8", "6")
    ]

    for idx, (param, auth, deliv) in enumerate(ctrl_data, start=1):
        row = ctrl_table.rows[idx]
        row.cells[0].text = param
        row.cells[1].text = auth
        row.cells[2].text = deliv
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = 'Calibri'
                    r.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # --- SECTION 4 ---
    add_heading_1("4. Solver Wall Clock Cost and Resource Projections")
    add_heading_2("4.1 Projection Basis and Scaling Assumptions")
    add_body_p("In accordance with Technical Director Marguerite Falk's projection basis memorandum (dated 10/09/2025), wall clock projections are established under firm rules:", bold_prefix="Methodology: ")
    add_body_p("1. Linear Scaling in Physical Time: For a fixed fine mesh (11.2M cells), fixed solver stack (fireFoam LES), and fixed core count, solver wall clock is strictly linear in simulated physical time. The production rate is established from the fine grid study run of record (simulated t = 40.00 s consumed 5 hours 45 minutes / 345 minutes wall clock).")
    add_body_p("2. Production Grid Anchor: The rate (40.00 s / 345 min = 0.1159 s/min, or 8.625 min per simulated second) is derived strictly from the production fine grid (0.50 m dx).")
    add_body_p("3. Matrix Pricing: Cost is quoted per case first, then multiplied by the governing SOW §3.1 matrix size (6 base cases: 2 directions × 3 wind speeds). Inlet changes do not alter per-case solver cost. No restart discounts are applied.")
    add_body_p("4. Solver Wall Clock Only: Metrics exclude queue wait, staging, meshing, decomposition, post-processing, and cloud provisioning latency.")

    add_heading_2("4.2 Wall Clock Projections")
    add_body_p("• Solver Wall Clock for One Authorized Case (endTime = 23.00 s):")
    add_body_p("  23.00 s × 8.625 min/s = 198.375 minutes = 3 hours 18 minutes (3h 18m).")
    add_body_p("• Solver Wall Clock for Full Matrix (6 Cases):")
    add_body_p("  6 cases × 198.375 minutes = 1,190.25 minutes = 19 hours 50 minutes (19h 50m).")

    add_heading_2("4.3 Basis Adherence, Time-Step Implications, and Attempt 3 Consumption")
    add_body_p("The projection basis can be strictly met across all specified conditions. The average time step behind the fine grid rate is approximately 2.20 ms, with maxCo = 0.90 governing Courant-limited excursions during peak convective shedding. If adaptive time-stepping encounters severe gradients, local time steps may compress transiently, but aggregate scaling remains linear over the 23.00 s window.")
    add_body_p("By comparison, Attempt 3 (stalled steady solve) consumed 6 hours 41 minutes (6h 41m) of wall clock on 64 cores—more than double the solver cost of one fully validated authorized transient case (3h 18m)—while producing zero valid transient deliverables. Furthermore, the downstream usability of Attempt 3 restart fields is zero; cycle-averaged restart fields from a stalled steady RANS/pseudo-transient solve are physically invalid as initial conditions for transient LES combustion runs because thermal and turbulent structures are inconsistent with transient fireFoam.")

    # --- SECTION 5 ---
    add_heading_1("5. Formal Reviewer & Stamp Block")
    add_body_p("This technical disposition has been prepared by the originating engineer and reviewed and approved by the Technical Director in accordance with firm QA verification standards.")
    
    # Sign-off block table
    sign_table = doc.add_table(rows=4, cols=2)
    sign_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sign_data = [
        ("Reviewing Engineer:", "Marguerite Falk, PE"),
        ("Professional Registration:", "Arizona PE #42798 (The CFD ME)"),
        ("Approval Date:", "10/10/2025"),
        ("Disposition Status:", "APPROVED — PROCEED TO TRANSIENT RUN AUTHORIZATION")
    ]
    for i, (l, v) in enumerate(sign_data):
        row = sign_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.text = l
        c1.text = v
        c0.paragraphs[0].runs[0].font.bold = True
        c0.paragraphs[0].runs[0].font.name = 'Calibri'
        c0.paragraphs[0].runs[0].font.size = Pt(10)
        c1.paragraphs[0].runs[0].font.name = 'Calibri'
        c1.paragraphs[0].runs[0].font.size = Pt(10)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # Stamp Boundary Language Callout Box (Bordered Paragraph)
    stamp_p = doc.add_paragraph()
    stamp_p.paragraph_format.space_before = Pt(12)
    stamp_p.paragraph_format.space_after = Pt(12)
    stamp_p.paragraph_format.left_indent = Inches(0.5)
    stamp_p.paragraph_format.right_indent = Inches(0.5)
    
    # Add border and background shading to stamp paragraph
    pPr = stamp_p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    for border_name in ['top', 'left', 'bottom', 'right']:
        b = OxmlElement(f'w:{border_name}')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), '24') # 3 pt
        b.set(qn('w:space'), '8')
        b.set(qn('w:color'), '003366')
        pbdr.append(b)
    pPr.append(pbdr)

    r_stamp_lbl = stamp_p.add_run("REGULATORY STAMP BOUNDARY STATEMENT:\n")
    r_stamp_lbl.font.name = 'Calibri'
    r_stamp_lbl.font.size = Pt(10)
    r_stamp_lbl.font.bold = True
    r_stamp_lbl.font.color.rgb = PRIMARY_COLOR

    r_stamp_txt = stamp_p.add_run("“CFD thermal analysis only. Fire-resistance rating certified separately by others.”")
    r_stamp_txt.font.name = 'Calibri'
    r_stamp_txt.font.size = Pt(11)
    r_stamp_txt.font.italic = True
    r_stamp_txt.font.bold = True
    r_stamp_txt.font.color.rgb = PRIMARY_COLOR

    doc.save("/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx")
    print("Successfully generated /filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx")

if __name__ == '__main__':
    create_disposition_document()
