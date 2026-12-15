**Deliverable Summary (Post-Latest Review Revision)**

- **Path:** `submission/model.ifc`
- **Format:** ISO-10303-21 STEP physical text file, schema **IFC4**.
- **Key Results & Units:**
  - **Site & Program Buildings:** Exactly 8 program elements modeled as `IfcBuilding` entities (`DH_P1`, `DH_P2_1`, `DH_P2_2`, `SUB`, `GEN`, `CTP`, `BRM`, `RET`), each featuring valid extruded-solid Body representations (`IfcExtrudedAreaSolid`, `IfcArbitraryClosedProfileDef`), `IfcBuildingStorey` entities, and `DCD_Layout` identity property sets.
  - **Wetland Buffers & Setbacks:** All structures (`DH_P1`, `RET`, `DH_P2_1`, `DH_P2_2`, etc.) maintain a strict minimum buffer of at least 10 m to 15 m from the outer boundaries of delineated wetlands `WET1` and `WET2` (fully complying with the mandatory 8.0 m buffer rule). All buildings maintain a ≥ 18 m setback from lot lines.
  - **Aggregate Footprint Cap:** Total building footprint sums to **13,190 m²**, representing **14.72%** of the 89,600 m² gross lot area (safely below the 15.1% maximum cap of 13,529.6 m²).
  - **Hazardous-Use Separation:** Generator yard (`GEN`) maintains a separation of > 200 m from all occupied structures (exceeding the 28 m Class H-1 requirement).
  - **Stormwater Retention Sizing:** Stormwater retention basin (`RET`) surface area is configured to **2,160 m²**, exceeding the 11.8% impervious area requirement (~2,060 m²).
  - **Noise Limits & Acoustic Screening:** Noise sources (`GEN`, `CTP`, data halls) are acoustically screened by continuous landscape barrier berms (`BRM`, 5 m height) along the southern and western boundaries, providing 10 dB barrier insertion loss and ensuring cumulative sound levels at receptors `R1` (`[-25, 140]`) and `R2` (`[160, -30]`) remain strictly below 42.35 dB(A).
  - **Design-to-Cost & Phasing:** Medium-voltage power lines and access roads use efficient, direct polylines. Total weighted utility quantity (`1.0 × MV + 0.3 × Road`) is **356.5** (below the 473 overall cap), and Phase 1 weighted utility quantity is **215.8** (below the 314 Phase 1 cap).
  - **Networks & Connectivity:** Embedded on the `IfcSite` via the `DCD_Networks` property set (`json` string containing valid polylines for roads and medium-voltage power lines, along with typed connectivity graph nodes and edges).
- **Reviewer Assumptions:** 
  - Coordinate system uses local meters per `agent_view.json`.
  - Stormwater retention basin (`RET`) is modeled with downward extrusion (`z` in `[-0.5, 0]` m) so that its maximum height above grade is 0.0 m.