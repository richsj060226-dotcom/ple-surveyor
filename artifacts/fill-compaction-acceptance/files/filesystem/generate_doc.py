import docx

doc = docx.Document('Thelbridge_Materials_Acceptance_Record_TEMPLATE.docx')

# Fill header fields
doc.paragraphs[3].text = "To:\tR. Marlbeck, Senior Project Director, Thornbury State University — Office of Capital Programs / Distribution List"
doc.paragraphs[4].text = "From:\tK. Tarbray, Materials / QA Reviewer, Thelbridge Project Management Services (Owner's Representative)"
doc.paragraphs[5].text = "Date:\t07/15/2026"
doc.paragraphs[6].text = "Subject:\tMaterials Acceptance Record: Slab-on-Grade Structural Fill Compaction, Block A Lift 6 — Closing Verification Register Item 054 (Field Density Report SF-26-0708)"

# 1. PURPOSE
doc.paragraphs[8].text = (
    "This Materials Acceptance Record formally closes Verification Register Item 054 for Birchwood Village Expansion, "
    "Package A, prior to the 07/20/2026 deadline. It evaluates the slab-on-grade structural fill compaction testing performed "
    "by Vantree Materials Testing on 07/08/2026 (Field Density Report SF-26-0708, issued 07/09/2026, covering Tests FD-14 "
    "through FD-17 on Block A Lift 6) against Specification Section 31 20 00 (Earth Moving, Rev.3). This record provides "
    "an explicit acceptance determination (REJECTED), establishes the governing acceptance basis and limits, evaluates testing "
    "compliance, and outlines mandatory corrective actions required before any capillary break course or slab-on-grade is constructed."
)

# 2. DOCUMENTS REVIEWED
doc.paragraphs[11].text = (
    "1. Specification Section 31 20 00, Earth Moving, Rev.3, issued 03/06/2026 (Calloway Braddock Structural Engineers).\n"
    "2. Verification Register — Package A, Thelbridge Project Management Services, Item 054.\n"
    "3. Field Density Report SF-26-0708, Vantree Materials Testing, LLC, tested 07/08/2026, issued 07/09/2026 (Tests FD-14 through FD-17).\n"
    "4. Contractor's Daily Placement Log, Fill Placement and Grading Records — Block A Slab-on-Grade, Rowan Bay Constructors (Record RB-FPR-BA-2026, covering 06/22/2026 – 07/08/2026).\n"
    "5. Laboratory Compaction Characteristics of Soil (Modified Proctor), Vantree Report VMT-25-0918-P04, issued 09/18/2025 (ASTM D1557 Method C, Larchwood Pit structural fill, γd,max = 128.4 pcf, wopt = 9.2%).\n"
    "6. Laboratory Compaction Characteristics of Soil (Standard Proctor), Vantree Report VMT-2024-0403-P1B, issued 04/04/2024 (ASTM D698 Method A, Wexford Ridge Borrow, γd,max = 118.6 pcf, wopt = 12.1%).\n"
    "7. Monthly Progress Report No. 014 (June 2026) and Progress Meeting Minutes No. 026 (07/09/2026)."
)

# 3. BASIS OF REVIEW
doc.paragraphs[14].text = (
    "The acceptance determination is governed by Specification Section 31 20 00 (Earth Moving, Rev.3) and supporting technical records:\n\n"
    "• Governing Standard (§1.2.A.2, §2.1.D): ASTM D1557 Method C (Modified Proctor) is the mandatory governing laboratory reference standard for Package A structural fill. Section 1.2.A.1 explicitly restricts ASTM D698 (Standard Proctor) to historical borrow characterization only and prohibits its use as an acceptance basis.\n\n"
    "• Reference Denominators: Vantree Laboratory Report VMT-25-0918-P04 establishes the approved Larchwood Pit structural fill reference values: Maximum Dry Density (γd,max) = 128.4 pcf and Optimum Moisture Content (wopt) = 9.2%.\n\n"
    "• Acceptance Criteria (§3.4.B): Structural fill shall be compacted to a dry density of not less than 95% of the maximum dry density determined by ASTM D1557 Method C (≥ 122.0 pcf) AND placed at a moisture content within −1% to +2% of optimum (8.2% to 11.2%). Both criteria must be satisfied independently at each test location.\n\n"
    "• Interpretation Rules (§3.4.D, §3.7.C): No test location shall be accepted on the basis of density alone or moisture alone. Isolated failing tests may not be averaged with adjacent passing tests. Compliance requires independent satisfaction of both criteria at every test location against the correct ASTM D1557 Method C denominators."
)

# 4. FINDINGS
doc.paragraphs[17].text = (
    "1. Fill Placement History: Rowan Bay Constructors placed Block A slab-on-grade structural fill in 6 lifts from 06/22/2026 to 07/08/2026, totaling 3.6 ft of compacted fill (El. 745.0 to 748.6) over an 11,400 sf footprint using approved Larchwood Pit material (Fill Placement Records — Block A Slab-on-Grade, pp. 1-3; Spec §2.1.A).\n\n"
    "2. Governing Laboratory Standard: Specification Section 31 20 00 Article 1.2.A.2 and Article 2.1.D mandate ASTM D1557 Method C (Modified Proctor) as the governing laboratory standard. Vantree Report VMT-25-0918-P04 establishes γd,max = 128.4 pcf and wopt = 9.2% for this fill (Proctor Report VMT-25-0918-P04, pp. 1-4).\n\n"
    "3. Laboratory Testing Error: In Field Density Report SF-26-0708 (dated 07/09/2026, pp. 1-2), Vantree Materials Testing evaluated Lift 6 field density tests (FD-14 through FD-17, tested 07/08/2026 at El. 748.6) against ASTM D698 Standard Proctor (γd,max = 118.6 pcf, wopt = 12.1%) from Report VMT-2024-0403-P1B (Wexford Ridge Phase 1 borrow). Spec Section 31 20 00 Article 1.2.A.1 explicitly restricts ASTM D698 to historical borrow characterization only.\n\n"
    "4. Corrected Test Evaluation: When evaluated against the correct ASTM D1557 Method C standard (γd,max = 128.4 pcf, wopt = 9.2%, allowable moisture 8.2% to 11.2%, minimum density 122.0 pcf), the four tests on Lift 6 perform as follows:\n"
    "   • FD-14 (Grid B-3, El. 748.6): Dry density = 124.8 pcf (97.2% — Pass); Moisture = 6.1% (Fail — too dry by 2.1% below allowable 8.2% lower limit). Overall: FAIL.\n"
    "   • FD-15 (Grid D-5, El. 748.6): Dry density = 123.5 pcf (96.2% — Pass); Moisture = 9.8% (Pass — within 8.2%–11.2% range). Overall: PASS.\n"
    "   • FD-16 (Grid F-4, El. 748.6): Dry density = 122.9 pcf (95.7% — Pass); Moisture = 10.4% (Pass — within 8.2%–11.2% range). Overall: PASS.\n"
    "   • FD-17 (Grid G-2, El. 748.6): Dry density = 126.1 pcf (98.2% — Pass); Moisture = 5.8% (Fail — too dry by 2.4% below allowable 8.2% lower limit). Overall: FAIL.\n"
    "   (Field Density Report SF-26-0708, pp. 1-2; Spec §3.4.B).\n\n"
    "5. Non-Compliance Conclusion: Tests FD-14 and FD-17 fail the mandatory moisture criteria of Specification Section 31 20 00 Article 3.4.B. Per Article 3.4.D and §3.7.C, failing tests cannot be accepted on density alone, nor averaged with passing tests (FD-15 and FD-16). Consequently, Lift 6 is non-conforming and rejected."
)

# 5. CONCLUSION AND RECOMMENDATION
doc.paragraphs[20].text = (
    "• Determination: REJECTED.\n\n"
    "• Acceptance Basis and Limits: Evaluated against Specification Section 31 20 00 (Earth Moving, Rev.3) and ASTM D1557 Method C (Vantree Report VMT-25-0918-P04: γd,max = 128.4 pcf, wopt = 9.2%), establishing minimum dry density of 122.0 pcf (95%) and an allowable moisture range of 8.2% to 11.2%.\n\n"
    "• Testing Evaluation: Field Density Report SF-26-0708 is invalid for acceptance purposes because Vantree utilized an incorrect Proctor standard (ASTM D698). When correctly evaluated against ASTM D1557 Method C, tests FD-14 (6.1% moisture) and FD-17 (5.8% moisture) fail moisture criteria.\n\n"
    "• Required Corrective Actions Before Slab Construction:\n"
    "  1. Rework: Rowan Bay Constructors shall moisture-condition and re-compact the failing areas of Lift 6 (zones represented by FD-14 and FD-17) by scarifying the surface, uniformly applying water to bring moisture content within the 8.2% to 11.2% range, and re-compacting per Spec §3.4.C.1.\n"
    "  2. Retesting: Vantree Materials Testing shall perform re-testing of the reworked areas in accordance with Spec §3.4.C.2, verifying that both density (≥ 122.0 pcf) and moisture (8.2%–11.2%) are independently satisfied.\n"
    "  3. Revised Report: Vantree shall issue a revised Field Density Report referencing ASTM D1557 Method C and documenting passing retest results for Lift 6.\n"
    "  4. Register Closure: Upon receipt of compliant retest results, Verification Register Item 054 shall be formally closed prior to 07/20/2026. No capillary break course or slab-on-grade construction shall commence on this fill until written acceptance is issued by Thelbridge."
)

# Sign-off block
doc.paragraphs[23].text = "Karen Tarbray, PE"
doc.paragraphs[24].text = "Materials / QA Reviewer"
doc.paragraphs[26].text = "07/15/2026"

output_path = "/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx"
doc.save(output_path)
print(f"Successfully generated {output_path}")
