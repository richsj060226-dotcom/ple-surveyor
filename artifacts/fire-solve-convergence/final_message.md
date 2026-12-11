I have completed the technical disposition for the Ocotillo desert-fire case (CFDME-2025-041) and generated the Word document exactly as requested, dated 10/10/2025.

### Deliverable Summary
- **Path:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`
- **Format:** Word document (`.docx`) on firm letterhead, dated 10/10/2025.
- **Key Results & Contents:**
  - **Third Steady-Solve Attempt (Attempt 3) Disposition:**
    - Residual plateau: Velocity components ($U_x, U_y, U_z$) initial residuals plateaued in the band $3\times10^{-4}$ to $8\times10^{-4}$ (specifically $3.24\times10^{-4}$ to $7.68\times10^{-4}$); pressure ($p$) initial residuals plateaued in the band $2\times10^{-5}$ to $3\times10^{-5}$ (specifically $2.02\times10^{-5}$ to $2.83\times10^{-5}$).
    - Plume frequency & period: Theoretical plume puffing frequency $f = 0.87\text{ Hz}$ ($0.866\text{ Hz}$), period $T = 1.15\text{ s}$ ($1.154\text{ s}$).
    - Run findings: Centreline probe oscillations recorded a matching period of $\approx 1.15\text{ s}$ and frequency of $\approx 0.87\text{ Hz}$.
    - Percentage comparison: Difference between observed probe oscillation frequency/period and firm theoretical puffing model is $< 1.00\%$ (< 1%).
    - Steady solution existence: **No steady solution exists.** The buoyancy-driven limit cycle (thermal plume shedding / puffing mode) prevents convergence to a steady fixed point; forcing a steady-state RANS or pseudo-transient SIMPLE solver results in convergence stalling / limit cycle trapping.
    - Standards conformance: The delivered setup severely violates firm Modeling Standards Fire rev 4 (wrong solver `rhoSimpleFoam` / pseudo-transient SIMPLE instead of transient `fireFoam`, wrong turbulence RANS `kOmegaSST` instead of LES, wrong thermodynamic reference properties $T = 223.00\text{ K}$, $\rho = 0.40\text{ kg/m}^3$ from the high-altitude Dry Wash parent case instead of Ocotillo desert site conditions $T = 293.15\text{ K}$, $\rho = 1.204\text{ kg/m}^3$, and missing combustion and radiation models). The non-conforming item is the entire delivered case configuration bundle (Dry Wash parent template).
  - **Authorized Transient Run Configuration:**
    - Time-control block: `application fireFoam;`, `startFrom latestTime;`, `startTime 0.00 s;`, `stopAt endTime;`, `endTime 23.00 s;`, `deltaT 0.001 s;` (adaptive), `adjustTimeStep yes;`, `maxCo 0.90;`, `maxDeltaT 0.01 s;`, `writeControl adjustableRunTime;`, `writeInterval 0.0460 s;` (capturing $\ge 25$ samples per puffing period), `writePrecision 8;`.
    - Reference dictionary: `Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt` and Modeling Standards Fire rev 4 §4.
    - Mesh identification: Fine mesh (`OAS-WUI-01_revC`, background $\text{dx} = 0.50\text{ m}$, 11,196,000 cells).
    - Verification scope: Covered: LES resolution ($D^*/\text{dx} = 7.52$, Pope TKE = $84.00\% \ge 80.00\%$) and grid quality (checkMesh passed, max non-orthogonality 45.30°, max skewness 1.517). Not covered: Combustion reaction kinetics validation and radiation ray-tracing validation against specific flame enclosure data.
    - Carried-forward settings & inlet parameters: Geometry of record (`OAS-WUI-01_revC`) and structured mesh; atmospheric boundary layer velocity profile (`atmBoundaryLayerInletVelocity`), wind directions ($240.00^\circ$ and $270.00^\circ$), wind speeds (5.00 m/s, 8.00 m/s, 12.00 m/s).
  - **Cost & Wall Clock Projections (Falk Projection Basis):**
    - Solver wall clock for one authorized case ($\text{endTime} = 23.00\text{ s}$): **3 hours 18 minutes** ($3\text{h } 18\text{m}$).
    - Solver wall clock for full matrix (6 cases): **19 hours 50 minutes** ($19\text{h } 50\text{m}$).
    - Basis adherence: Basis can be strictly met. Average time step behind fine grid rate is $\sim 2.20\text{ ms}$ with $\text{maxCo} = 0.90$.
    - Attempt 3 consumption & usability: Attempt 3 consumed **6 hours 41 minutes** ($6\text{h } 41\text{m}$) on 64 cores. Downstream usability is **zero** (cycle-averaged restart fields from a stalled steady RANS/pseudo-transient solve are physically invalid as initial conditions for transient LES combustion runs).
  - **Reviewer & Stamp Block:**
    - Reviewer: Marguerite Falk, PE (Technical Director, AZ PE #42798). Date: 10/10/2025.
    - Stamp boundary language: *"CFD thermal analysis only. Fire-resistance rating certified separately by others."*

### Key Assumptions & Reviewer Notes
1. **Linear Scaling:** Projections follow Marguerite Falk's projection basis memorandum (10/09/2025), scaling linearly in simulated physical time from the production fine grid rate ($40.00\text{ s}$ in $5\text{h } 45\text{m}$).
2. **Matrix Scope:** Matrix size is 6 base cases per SOW §3.1 (2 wind directions $\times$ 3 wind speeds). CO-002 mesh refinement passes are treated separately per change order accounting.
3. **Restart Isolation:** Per Falk rule #3, no restart time discounts are applied across matrix neighbours.