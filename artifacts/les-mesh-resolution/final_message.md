I've written the Word note for Marguerite. The short answer is that Item 4 cannot close on rev B as written. It can close on what is already on the file server if she accepts one decision and the report is revised.

**Where the plume resolution index lands.** The report's results come from the fine grid of the three-grid study, which the report uses as its reporting grid; the six production cases haven't been run.
- **Plume length scale:** D* = 3.74 m for 30.1 MW. The report carries 3.76 m, a 0.5 % arithmetic slip from the scoping memo; I recomputed it from the standard's formula.
- **Cell size:** the report's 7.5 divides D* by the 0.5 m background cell. The fine grid adds two refinement levels over the fire, so the cells in the plume region are **0.125 m**. The study header and report §6.2 say this. The smallest cell volume in each grid's mesh check also works out to exactly the background size divided by 4 on all three grids.
- **Result:** D*/dx ≈ **30**, which is outside the 5–10 band on the high side, so **our band is not met**. Coarse and medium grids give about 15 and 21, also too high.

**What acceptance rests on, and the decision for Marguerite.** With the band missed, acceptance rests only on the resolved-energy check: 84 % against the required 80 %, from one probe on the plume centreline. The QA standard allows either test on its own. But it also says "both" is the default for authority-having-jurisdiction or life-safety use, and this work backs the client's residential wildfire claim. **Decision D1 (Marguerite):** is that life-safety use, and is accepting on the energy check alone acceptable? The scoping memo she countersigned also says 7.5 "confirms" adequate resolution, and that needs correcting.

**Was the energy figure taken in the region the index describes?** No. The 7.5 describes the 0.5 m background cells, while the probe sits about 2.8 m above the source, inside the 0.125 m cells. Once the index is restated at 0.125 m, both figures describe the same region. The averaging window (t ≈ 8–40 s, about 28 puffing cycles) meets the 10-cycle minimum. That the probe is inside the refined zone is inferred, not documented: the zone's dimensions aren't recorded, and the mesh settings files for the study aren't on the server.

**Do the ambient values represent the site?** No. 1.204 kg/m³ and 293.15 K are sea-level standard air at 20 °C. The site is 35–42 °C at about 750 m elevation, roughly 92.6 kPa; the 750 m comes from the wind-load memo and is approximate. Under the ideal gas law, density times temperature equals pressure over the gas constant, so temperature drops out of D* and only elevation moves it. At site conditions D* rises about 3.6 % to **3.88 m**, giving D*/dx ≈ 31. The verdict doesn't change.

**What would settle the item, with no new runs:**
1. Marguerite decides D1.
2. Rev C states D*, dx = 0.125 m, D*/dx ≈ 30 (band not met), and the 84 % with probe location and averaging window in the Verification section itself. The standard doesn't allow these values to sit only in an appendix.
3. The three-grid table moves to an appendix labelled as a sensitivity study, and the "within band / pass on both" claims come out of Appendix C, the study file, the meshing log and the scoping memo.
4. Someone confirms the refined zone's extent and the probe coordinates from the study's mesh settings files.
5. **Decision D2 (Marguerite / Gordon):** quote D* at standard (3.74 m) or site conditions (3.88 m). Either works for this item; site conditions are easier to defend.

If Marguerite requires both tests, the item can't close without a new mesh with plume-region cells of about 0.39–0.78 m, which means a new run.

**Outside this item:** the production mesh isn't the one that was checked, and the only solver log on file is a steady RANS run, not LES. Both belong to the open solver items (2/3).

Files are in /filesystem:
- CFDME-2025-041_resolution_note_revA.docx