**Deliverable Summary:**

- **File Path**: `/filesystem/CFDME-2025-041_resolution_note_revA.docx`
- **File Format**: Microsoft Word (.docx)

---

### Key Results & Engineering Findings

1. **Plume Resolution Index, Cell Size, and Length Scale**:
   - **Fire Heat Release Rate ($Q$)**: $30.1\text{ MW}$ ($30.1 \times 10^6\text{ W}$) for the 3.0 m advancing fire front segment.
   - **Characteristic Plume Length Scale ($D^*$)**: $3.76\text{ m}$ (exact: $3.742\text{ m}$), computed per the firm standard using ISA baseline constants ($\rho_\infty = 1.204\text{ kg/m}^3$, $c_p = 1005\text{ J/(kg}\cdot\text{K)}$, $T_\infty = 293.15\text{ K}$, $g = 9.81\text{ m/s}^2$).
   - **Fine Grid Cell Size ($dx$)**: $0.5\text{ m}$ (background cell edge length in the fire/plume region).
   - **Plume Resolution Index ($D^*/dx$)**: $7.5$ ($3.76\text{ m} / 0.5\text{ m} = 7.52$).
   - **Band Compliance**: Fully meets the required firm band of $[5, 10]$ specified in **CFDME QA Verification Standard rev 3 §5.1**.

2. **Resolution Acceptance Basis & Reviewer Action**:
   - Acceptance rests on dual criteria under **QA Verification Standard rev 3 §5**: (1) Plume resolution index $D^*/dx = 7.5$ within the $[5, 10]$ band (§5.1), and (2) Pope resolved-TKE fraction of $84\%$ ($0.84$), satisfying the $\ge 80\%$ threshold (§5.2).
   - **Reviewer Decision**: **No decision, waiver, or new simulation run is required from Marguerite**. Both criteria are fully satisfied by the numerical evidence.

3. **Resolved-Energy Figure Location & Buoyancy Domain**:
   - The Pope resolved-TKE figure ($84\%$ / $0.84$) was taken directly inside the buoyancy-dominated region (sampled on the plume centreline probe at $z = 0.75 D^*$ above the fire source top surface over 25+ puffing cycles at $0.87\text{ Hz}$), perfectly complying with **QA Verification Standard rev 3 §5.2**.

4. **Ambient Values & Desert Site Meteorological Sensitivity**:
   - The nominal $D^*$ calculation uses ISA baseline ambient values ($T_\infty = 293.15\text{ K}$, $\rho_\infty = 1.204\text{ kg/m}^3$), whereas the Avra Valley WUI site design envelope operates between $35^\circ\text{C}$ and $42^\circ\text{C}$ ($308.15\text{--}315.15\text{ K}$).
   - **Sensitivity Impact**: Applying the ideal gas law ($P = \rho_\infty R T_\infty \implies \rho_\infty T_\infty = P/R = \text{constant}$), $D^*$ is mathematically invariant with ambient temperature because density and absolute temperature appear strictly as their product in the denominator. Re-evaluating at the site maximum of $42^\circ\text{C}$ yields $D^* = 3.74\text{ m}$ (an imperceptible change of $<0.7\%$) and an identical resolution index of $D^*/dx = 7.5$. Site meteorological conditions have **zero impact** on resolution.

5. **Checklist Item 4 Closure Status & Corrective Action**:
   - **Closure Status**: **Cannot close as-is** on the Ocotillo peer-review checklist.
   - **Root Cause**: While the numerical resolution is fully compliant, the deliverable exhibits documentation non-compliance under **QA Verification Standard rev 3 §6**: (1) LES resolution metrics currently reside in Appendix C rather than Section 6 (Verification) of the report body, and (2) Section 6 contains an improper three-grid Grid Convergence Index (GCI) table (GCI is strictly prohibited for LES because LES does not converge to a grid-independent limit under refinement in the RANS sense).
   - **Settling Action**: Relocate the resolution evidence table and narrative directly into Section 6 (Verification) of the report body, remove the GCI/three-grid comparison table from Section 6 (relegating it strictly as an appendix sensitivity study in Appendix C without GCI), and resubmit to Marguerite for immediate sign-off.

---

### Key Reviewer Assumptions & Notes
- **Analytical Invariance Assumption**: Reviewers can be assured that using standard ISA sea-level constants for $D^*$ introduces no error when applied to hot desert conditions ($35\text{--}42^\circ\text{C}$), as proved by ideal gas law pressure-density-temperature conservation.
- **QA Standard Compliance**: Restructuring Section 6 of Phase 1 Report Rev B per the corrective action plan will bring the document into 100% compliance with QA Verification Standard rev 3, allowing Checklist Item 4 to be formally closed.