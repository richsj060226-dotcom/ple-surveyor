**Deliverable Summary**

- **Deliverable Path:** `Thelbridge_Verification_Memo_Item051_BlockC.docx`
- **Format:** Microsoft Word (.docx) based on `Thelbridge_Verification_Memo_TEMPLATE_v1.docx`
- **Sender / Recipient / CC:** Rahul Nimkar (Geotechnical Reviewer) to Adrian Vance (Project Engineer), copied to Rachel Marlbeck (Program Director).
- **Date:** 07/20/2026.

---

### Key Findings & Working Results
1. **Scope and Review Basis:** Item 051 on the Package A Verification Register (`Thelbridge_Verification_Register_PkgA.xlsx`) covers Block C spread-footing foundations and long-term settlement over the compressible Stratum 2 CL clay aquitard. The review evaluated Calloway Braddock calculation CB-GEO-007 against Kelbrook Geotechnical Investigation Report (GIR) Rev.2 (§5.2, §8.1, §9.1) and Vantree laboratory test report VMT-2025-0109-CON (ASTM D2435).
2. **Calculation Deficiency (CB-GEO-007):** While immediate elastic settlement was evaluated via the Schmertmann method on Sheet 3 (max $S_i = 0.90$ in at footing F-C6, satisfying serviceability), Sheet 4 ("Consolidation") omitted the mandatory primary consolidation calculation with the statement *"Not computed. Serviceability taken from the immediate settlement result on Sheet 3."*
3. **Independent Consolidation Settlement Computation:** Applying Terzaghi’s one-dimensional consolidation equation for normally/lightly overconsolidated clay ($H = 18.0$ ft from El. 738.0 to 720.0, $e_0 = 0.92$, $C_c = 0.28$, $C_r = 0.045$, effective overburden $\sigma'_0 = 1,850$ psf at mid-layer El. 729.0, preconsolidation pressure $\sigma'_p = 1,900$ psf, and applied net stress increase $\Delta\sigma = 900$ psf):
   - **Recompression Range ($\sigma'_0$ to $\sigma'_p$):** $S_{c1} = \frac{0.045}{1.92} \times 18 \times \log_{10}(1900/1850) = 0.0586$ inches.
   - **Virgin Compression Range ($\sigma'_p$ to $\sigma'_0 + \Delta\sigma$):** $S_{c2} = \frac{0.28}{1.92} \times 18 \times \log_{10}(2750/1900) = 5.0582$ inches.
   - **Total Primary Consolidation Settlement:** $S_c = S_{c1} + S_{c2} = 5.12$ inches.
   - *Comparison to Tolerance:* The projected long-term consolidation settlement (~5.12 in) exceeds the project total settlement tolerance ($\le 1.0$ inch) by over 500%. (Cross-checked against Kelbrook GIR Table 8-1 sensitivity interpolation of ~5.4 in).
4. **Field Monitoring Correlation:** Review of Block C settlement monitoring records (`Settlement_Monitoring_BlockC.xlsx`, Round 15, dated 06/26/2026) shows cumulative settlement at worst point MP-7 (Column C-7) has reached 0.61 inches, with the rate increasing (concave downward curve showing no stabilization), confirming that primary consolidation is actively developing.

---

### Disposition & Required Corrective Action
- **Disposition:** **REJECTED / HOLD WITHHELD** (Verification Register Item 051 status: **Open / Not Verified**).
- **Required Corrective Action:** 
  1. Calloway Braddock Structural Engineers, LLC (Structural Engineer of Record, Gregory Nash, PE) must formally revise Calculation CB-GEO-007, complete the primary consolidation analysis on Sheet 4, and re-evaluate Block C foundation design.
  2. Per Kelbrook GIR Rev.2 (§9.1), the design team must either reduce stress increase (via footing size adjustment or combination into a mat) or re-design Block C foundations to deep foundations (driven piles or drilled piers bypassing the compressible aquitard).
  3. Rowan Bay Constructors shall maintain bi-weekly settlement monitoring.
  4. Written hold-point clearance for Item 051 is withheld pending EOR re-design and resubmittal.