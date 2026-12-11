import docx

def create_memo():
    doc = docx.Document('./Thelbridge_Verification_Memo_TEMPLATE_v1.docx')
    
    # Update header metadata (paragraphs 3 to 6)
    doc.paragraphs[3].text = "To:\tAdrian Vance, Project Engineer (CC: Rachel Marlbeck, Program Director)"
    doc.paragraphs[4].text = "From:\tRahul Nimkar, Geotechnical Reviewer"
    doc.paragraphs[5].text = "Date:\t07/20/2026"
    doc.paragraphs[6].text = "Subject:\tVerification Memorandum: Item 051 — Block C Spread Footings and Long-Term Settlement (Stratum 2 CL Clay)"
    
    # Section 1: Purpose
    doc.paragraphs[8].text = (
        "This verification memorandum addresses Item 051 on the Package A Verification Register "
        "(Thelbridge_Verification_Register_PkgA.xlsx), assigned to Rahul Nimkar and due on 07/20/2026. "
        "Item 051 covers the Block C spread-footing foundations and the long-term primary consolidation "
        "settlement of the underlying compressible Stratum 2 CL clay aquitard. This review evaluates "
        "whether Calloway Braddock's structural calculation CB-GEO-007 is complete, verifies whether "
        "predicted long-term settlement satisfies project serviceability criteria (1.0 in total / 0.5 in "
        "differential), and correlates analytical predictions with empirical settlement monitoring records "
        "prior to the Level-3 structural placement hold-point on 07/22/2026."
    )
    
    # Section 2: Documents Reviewed
    doc.paragraphs[11].text = (
        "1. Kelbrook Geotechnical, Inc., Geotechnical Investigation Report Package A, Rev.2 (dated December 12, 2024; specifically Section 5.2 [One-Dimensional Consolidation Testing], Section 6.3 [Groundwater & Aquifers], Section 8.1 [Consolidation of the Clay Aquitard], Section 9.1 [Block C Spread Footings], Table 5-1 [Consolidation Parameters], and Table 8-1 [Settlement Sensitivity]).\n"
        "2. Vantree Materials Testing, LLC, Laboratory Consolidation Test Report, ASTM D2435, Report VMT-2025-0109-CON (dated January 9, 2025; Talia Brennard, PE; samples B-06 U3 and B-08 U2).\n"
        "3. Calloway Braddock Structural Engineers, LLC, Calculation CB-GEO-007, 'Block C Spread Footing Settlement' (dated September 30, 2025; Gregory Nash, PE; including Sheet 2 [Inputs], Sheet 3 [Schmertmann Immediate Settlement], Sheet 4 [Consolidation], and Sheet 5 [Input Parameters]).\n"
        "4. Thelbridge Project Management Services, Thelbridge Review Comment and Verification Register — Package A (Thelbridge_Verification_Register_PkgA.xlsx, Item 051).\n"
        "5. Specification Section 31 20 00, 'Earth Moving' (Rev.3).\n"
        "6. Rowan Bay Constructors, Settlement Monitoring Records — Block C (Settlement_Monitoring_BlockC.xlsx, Round 15 readings through 06/26/2026).\n"
        "7. Geotechnical Index Test Data and Consolidation Test Data D2435 spreadsheet."
    )
    
    # Section 3: Basis of Review
    doc.paragraphs[14].text = (
        "The review was conducted in accordance with Thelbridge verification protocols, Specification Section 31 20 00, "
        "and Owner Directive email dated 07/06/2026 (Rachel Marlbeck to Adrian Vance). The technical basis applied "
        "consists of:\n"
        "• Verifying structural calculation CB-GEO-007 against Kelbrook GIR Rev.2 requirements (§8.1 and §9.1), "
        "which mandate explicit computation of one-dimensional primary consolidation settlement for normally-consolidated "
        "Stratum 2 CL clay beneath Block C spread footings.\n"
        "• Cross-checking soil parameters from Vantree Report VMT-2025-0109-CON and GIR Table 5-1: compressible layer "
        "thickness H = 18.0 ft (El. 738.0 to 720.0), initial void ratio e₀ = 0.92, compression index C_c = 0.28, "
        "recompression index C_r = 0.045, effective overburden pressure at mid-layer (El. 729.0) σ'₀ = 1,850 psf, "
        "and preconsolidation pressure σ'p = 1,900 psf (OCR = 1.03, essentially normally consolidated).\n"
        "• Verifying the applied net stress increase at mid-layer under service loads: Δσ = 900 psf (established in "
        "calculation CB-GEO-007, Sheet 2).\n"
        "• Comparing computed settlement against project structural serviceability criteria (Owner's Basis of Design "
        "Memorandum Rev.1 / Structural Specifications): Maximum total settlement ≤ 1.0 in; maximum differential settlement ≤ 0.5 in.\n"
        "• Correlating analytical settlement findings with field survey monitoring records (Round 15, dated 06/26/2026)."
    )
    
    # Section 4: Findings
    doc.paragraphs[17].text = (
        "1. Omission of Primary Consolidation Analysis in Calculation CB-GEO-007 (Kelbrook GIR Rev.2 §8.1 & §9.1; CB-GEO-007 Sheets 3–4).\n"
        "Calculation CB-GEO-007 correctly evaluates immediate (elastic) settlement using the Schmertmann strain-influence "
        "method on Sheet 3 (max S_i = 0.90 in at footing F-C6), but Sheet 4 ('Consolidation') is blank and explicitly states: "
        "'Not computed. Serviceability taken from the immediate settlement result on Sheet 3.' This omits the mandatory "
        "primary consolidation analysis required by Kelbrook GIR Rev.2 (§8.1 and §9.1) for normally-consolidated clay.\n\n"
        "2. Independent Geotechnical Computation of Long-Term Primary Consolidation Settlement (Terzaghi 1D Equation; VMT-2025-0109-CON; GIR Table 5-1).\n"
        "An independent geotechnical calculation was performed using Terzaghi's one-dimensional consolidation equation "
        "for lightly overconsolidated / normally consolidated clay (σ'₀ = 1,850 psf, σ'p = 1,900 psf, σ'₀ + Δσ = 2,750 psf, "
        "C_r = 0.045, C_c = 0.28, e₀ = 0.92, H = 18.0 ft):\n"
        "  • Recompression range (σ'₀ to σ'p): Sc1 = [ C_r / (1 + e₀) ] · H · log₁₀(σ'p / σ'₀) = [ 0.045 / 1.92 ] · 18 ft · log₁₀(1900 / 1850) = 0.0586 in (0.0049 ft).\n"
        "  • Virgin compression range (σ'p to σ'₀ + Δσ): Sc2 = [ C_c / (1 + e₀) ] · H · log₁₀((σ'₀ + Δσ) / σ'p) = [ 0.28 / 1.92 ] · 18 ft · log₁₀(2750 / 1900) = 5.0582 in (0.4215 ft).\n"
        "  • Total Long-Term Primary Consolidation Settlement: Sc = Sc1 + Sc2 = 0.0586 in + 5.0582 in = 5.1169 in (~5.12 inches).\n"
        "This projected long-term settlement of ~5.12 inches exceeds the project total settlement tolerance of 1.0 inch by more than 500%.\n\n"
        "3. Field Settlement Monitoring Correlation (Settlement_Monitoring_BlockC.xlsx, Round 15, dated 06/26/2026).\n"
        "Review of the Block C settlement monitoring log indicates that cumulative settlement at worst-case monitoring point "
        "MP-7 (Column C-7, heaviest tributary load) has reached 0.61 inches as of June 26, 2026. Furthermore, the round-to-round "
        "increment and rate are increasing (rate in the latest 3 bi-weekly rounds equals or exceeds early rounds; trend curve "
        "is concave downward, showing no sign of stabilization). This empirical trend confirms that primary consolidation "
        "is actively developing and will substantially exceed the 1.0-inch allowable structural limit as upper-level loads "
        "and superimposed dead loads are fully realized.\n\n"
        "4. Cross-Reference to Kelbrook GIR Table 8-1 Sensitivity Analysis (Kelbrook GIR Rev.2 Table 8-1).\n"
        "Kelbrook GIR Table 8-1 indicates that for a stress increase q = 1,000 psf at mid-layer, computed consolidation settlement "
        "is 5.9 in; for q = 600 psf, it is 3.8 in. Interpolating for Δσ = 900 psf yields approximately 5.4 in, which closely aligns "
        "with our independent calculation of 5.12 in. Thus, the magnitude of the projected consolidation settlement is verified and robust."
    )
    
    # Section 5: Conclusion and Recommendation
    doc.paragraphs[20].text = (
        "Determination and Disposition:\n"
        "REJECTED / HOLD WITHHELD (Verification Register Item 051 status: Open / Not Verified).\n\n"
        "Evaluation:\n"
        "Calculation CB-GEO-007 is incomplete and structurally deficient. While immediate settlement (0.90 in) satisfies "
        "serviceability criteria, the calculation omits primary consolidation settlement of the 18-ft Stratum 2 CL clay layer. "
        "Independent geotechnical computation establishes a projected long-term consolidation settlement of ~5.12 inches, "
        "which exceeds the 1.0-inch allowable structural tolerance by over 500%. This finding is corroborated by field "
        "settlement monitoring (0.61 in cumulative at MP-7 on 06/26/2026 with an accelerating, non-stabilizing rate).\n\n"
        "Required Corrective Action & Responsibilities:\n"
        "1. Calloway Braddock Structural Engineers, LLC (Structural Engineer of Record, Gregory Nash, PE) is required "
        "to formally revise Calculation CB-GEO-007, complete the primary consolidation analysis on Sheet 4, and re-evaluate "
        "Block C foundation design.\n"
        "2. In accordance with Kelbrook GIR Rev.2 (§9.1), the design team must either (a) adjust footing sizes/spacings "
        "or combine footings into a mat to reduce stress increase, or (b) re-design Block C foundations to deep foundations "
        "(driven piles or drilled piers deriving capacity beneath the Stratum 2 clay layer, bypassing the compressible aquitard).\n"
        "3. Rowan Bay Constructors shall continue bi-weekly settlement monitoring at Block C.\n"
        "4. Written clearance for Item 051 cannot be issued, and Block C foundation verification remains withheld pending "
        "EOR re-design and resubmittal."
    )
    
    # Update signature block (paragraphs 23-26)
    doc.paragraphs[23].text = "Rahul Nimkar"
    doc.paragraphs[24].text = "Geotechnical Reviewer"
    doc.paragraphs[25].text = "Thelbridge Project Management Services - Owner's Representative"
    doc.paragraphs[26].text = "07/20/2026"
    
    doc.save("Thelbridge_Verification_Memo_Item051_BlockC.docx")
    print("Successfully created Thelbridge_Verification_Memo_Item051_BlockC.docx")

if __name__ == '__main__':
    create_memo()
