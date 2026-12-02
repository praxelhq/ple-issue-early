import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
d = docx.Document()
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
hp = d.sections[0].header.paragraphs[0]
hp.text = "THE CFD ME   |   Tucson, Arizona   |   AZ PE #48213   |   CFDME-2025-041 rev A"
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fp = d.sections[0].footer.paragraphs[0]
fp.text = ("The CFD Mechanical Engineer, LLC | 4820 E River Rd, Suite 220, Tucson, AZ 85718 | "
           "File: CFDME-2025-041_transient_solve_disposition_revA.docx | rev A | 10/10/2025")
def H(t): d.add_heading(t, level=2)
def P(t, b=False):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = b; return p
def B(t): d.add_paragraph(t, style='List Bullet')
def T(rows, hdr=True):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            t.cell(i, j).text = str(c)
            if hdr and i == 0:
                for run in t.cell(i, j).paragraphs[0].runs: run.bold = True
    d.add_paragraph()
t = d.add_heading("TECHNICAL NOTE — DISPOSITION OF STEADY-SOLVE ATTEMPT 3 AND AUTHORIZATION OF TRANSIENT SOLVE", level=1)
T([["Project", "CFDME-2025-041 Ocotillo WUI Wildfire, Phase 1 (SOW CFDME-2025-041-SOW-01, signed 10/08/2025)"],
   ["Subject run", "log.solve_20251009_attempt3.txt — SLURM job 41304 (borrego), Mulshi Simulation Labs (operator S. Bhatia)"],
   ["Prepared by", "Gordon Selby, PE — Owner & Principal Engineer, AZ PE #48213"],
   ["Reviewer", "Marguerite Falk, PE — Technical Director & Reviewing Engineer, AZ PE #42798"],
   ["Date", "10/10/2025"],
   ["Disposition", "REJECTED — no fourth steady attempt. Replace with the transient LES run authorized in Section 4."]], hdr=False)

H("1. Disposition summary")
B("The residual plateau in attempt 3 is the physical puffing of the plume, not a solver defect. Predicted (Cetegen–Ahmed, D = 3.0 m): f = 0.87 Hz, period 1.15 s. Observed in the run: period about 1.15 s, f = 0.87 Hz. The two agree to within 0.41 % (period -0.41 %, frequency +0.41 %).")
B("No steady solution exists for this problem (Modeling Standard rev 4 §4). Under-relaxation, tighter pressure tolerances or looser residual controls cannot converge it. Mulshi's Recommendations 1 to 3 are rejected. Option 3, which uses the cycle-averaged field as an initial condition, is specifically prohibited (§3.6).")
B("The delivered setup does not conform on solver mode, turbulence closure, radiation banding, time control and inlet flow direction (Section 3).")
B("Authorized run: transient fireFoam LES on the revC production mesh, endTime 31.10 s, writeInterval 0.0461 s, maxCo 0.9, maxDeltaT 0.01 s (Section 4).")
B("Cost: the firm projection basis (Falk, 10/09/2025) cannot be met yet, because no transient run of record exists on the production mesh. The figure available is 4 h 28 min per case and 26 h 49 min for the 6-case matrix (solver wall clock). It is indicative only and is a lower bound. Attempt 3 used 6 h 41 min, about 1.49 times one indicative case, and produced 0.00 s of physical simulated time (Section 6).")

H("2. Residual plateau — physical puffing frequency")
P("Governing source: CFDME Modeling Standards — Fire rev 4 §4, f = 1.5·D^(-1/2) Hz with D in m. D = 3.0 m is the LES sub-domain fire-front segment set in the scoping memo of 10/08/2025, §5.")
T([["Quantity", "Predicted (§4)", "Attempt 3 (log)", "Difference"],
   ["Puffing frequency", "0.87 Hz (0.8660 Hz)", "0.87 Hz (1/1.15 s = 0.8696 Hz)", "+0.41 %"],
   ["Puffing period", "1.15 s (1.1547 s)", "1.15 s (~1150 outer iterations ≈ 1.15 s pseudo-time)", "-0.41 %"],
   ["Probe 0 amplitude (x = 1.5 m, z = 8 m)", "—", "≈40 K peak-to-peak T; ≈2.4 m/s peak-to-peak Uz", "—"]])
P("Independent check: the fluid-only three-grid LES study recovered periods of 1.14 s, 1.15 s and 1.15 s on the coarse, medium and fine grids. These match the correlation and the attempt-3 plateau. The plateau began at about iteration 400. Ux initial residual stayed in a band of 3e-4 to 8e-4 (dimensionless) and p in a band of 2e-5 to 3e-5. The band did not settle even after the operator loosened the tolerances at iterations 500 and 700.")
P("Caveat on the observed value: Mulshi's period comes from an autocorrelation in solver pseudo-time. It is not a time-accurate measurement. The stated period of 1150 iterations is also longer than the roughly 400-iteration plateau window it was taken from. The agreement shows the residual signal has the puffing signature. It is not a validated frequency measurement. The authorized transient run will measure it properly.")
P("Finding: a steady solution does not exist. The plume necks, sheds and re-forms at a deterministic physical frequency, so no time-invariant field exists for any residual schedule to converge to (§4). Attempts 1 to 3 were trying to converge to something that does not exist. A fourth steady attempt is not authorized.")

H("3. Delivered setup against firm standards")
T([["Item", "Delivered (attempt 3)", "Standard", "Status / required correction"],
   ["Solver mode", "fireFoam forced into outer-loop SIMPLE; time = iteration count; under-relaxation U 0.3, p 0.2, h 0.5", "Mod. Std §3.6, §4: transient; steady substitution forbidden", "NON-CONFORMING — run transient PIMPLE with adaptive Courant-controlled Δt; remove residualControl, residualControlOverride.dict and the under-relaxation used as a steady device"],
   ["Turbulence", "RAS kEpsilon", "§5: LES, dynamic Smagorinsky or WALE", "NON-CONFORMING — use WALE (preferred: the conjugate wall carries thermal load) and record the choice in the setup memo"],
   ["Combustion", "EDC (v2005)", "§3.3 EDC", "Conforms"],
   ["Radiation", "fvDOM, 32 rays, greyMeanCombustion (single grey band)", "§3.4 / App. A: 4 angular directions, 2 bands split at 2.5 µm", "NON-CONFORMING — set 4 directions and 2 bands per App. A; absorption/emission tied to the product composition"],
   ["Thermophysics", "hePsiThermo, reactingMixture, JANAF, Sutherland", "§3.5 JANAF from firm library", "Conforms (fluid). Solid regions: temperature-dependent k, ρ, cp still to be confirmed (§3.5 / §6)"],
   ["Wind inlet type", "atmBoundaryLayerInletVelocity, with k and epsilon ABL inlets", "§3.2", "Conforms on type. Turbulence companion fields must be matched to the LES SGS closure"],
   ["Inlet flowDir", "(cos 240°, sin 240°, 0) = (-0.500, -0.866, 0)", "Units SOP §2: compass, north = 0°, clockwise", "NON-CONFORMING — wind FROM 240° flows toward 060°: flowDir = (0.866, 0.500, 0) with x = east, y = north. The probe 3 reading U ≈ (8.00, 0.13, 0.02) m/s does not match the stated vector either. OPEN: confirm mesh axis orientation"],
   ["Time control", "endTime 2000, deltaT 0.01, adjustTimeStep no, writeControl timeStep, writeInterval 100", "§4 mandatory entries", "NON-CONFORMING — replace with the Section 4 block. The delivered controlDict also does not match the run record (log ended at endTime = 800 iterations)"],
   ["Geometry", "OAS-WUI-01_revC", "SOW §2 geometry of record", "Conforms. revD (parapet, 10/09/2025) needs a change order under SOW §8 and is NOT authorized"],
   ["Archived DWA-derived setup", "rhoSimpleFoam, kOmegaSST, ρ = 0.4 kg/m³, no combustion or radiation", "§7: no cross-regime reuse", "NON-CONFORMING — do not carry forward. Superseded and excluded"]])
H("4. Authorized run — time-control block")
P("Basis: Modeling Standard rev 4 §4 mandatory entries. The case-specific ceiling maxDeltaT is taken from the firm reference dictionary (Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt): 0.01 s.")
B("Largest allowed write interval: at least 25 samples per puffing period gives 1.1547 s / 25 = 0.04619 s. Rounded down to 0.0461 s, this gives 25.05 samples per period. Rounding to 0.0462 s would give 24.99 samples per period and would not conform.")
B("Shortest allowed end time: startup + 20 periods = 8.00 s + 20 × 1.1547 s = 31.09 s, rounded up to 31.10 s so that the 23.09 s statistics window is not cut short. The 8.00 s startup is the initial-transient clearance seen in the three-grid study. OPEN: confirm it on the production mesh. If the transient clears later, extend endTime so that 23.09 s remains after clearance.")
T([["Entry", "Authorized", "Mulshi delivered", "Differs?"],
   ["application", "fireFoam", "fireFoam", "same"],
   ["startFrom", "latestTime", "startTime", "DIFFERS"],
   ["startTime", "0 s", "0", "same (unit added)"],
   ["stopAt", "endTime", "endTime", "same"],
   ["endTime", "31.10 s", "2000 (pseudo-time / iterations)", "DIFFERS"],
   ["deltaT (initial)", "0.001 s", "0.01", "DIFFERS"],
   ["adjustTimeStep", "yes", "no", "DIFFERS"],
   ["maxCo", "0.9 (dimensionless)", "absent", "DIFFERS"],
   ["maxDeltaT", "0.01 s", "absent", "DIFFERS"],
   ["writeControl", "adjustableRunTime", "timeStep", "DIFFERS"],
   ["writeInterval", "0.0461 s", "100 (time steps)", "DIFFERS"],
   ["purgeWrite", "0", "0", "same"],
   ["writeFormat", "ascii", "ascii", "same"],
   ["writePrecision", "8", "6", "DIFFERS"],
   ["writeCompression", "off", "off", "same"],
   ["timeFormat", "general", "general", "same"],
   ["runTimeModifiable", "true", "true", "same"]])

H("5. Mesh, verification coverage and carry-forward")
P("Attempt 3 ran on the revC production conjugate mesh (snappyHexMesh job borrego/41287, R. Ellsworth, 10/09/2025): 11,214,862 cells, domain (-60, -60, 0) m to (60, 60, 40) m, 5 cellZones (fluid, outerLeaf, cavity, innerLeaf, ties), max non-orthogonality 58.34°, max skewness 2.14 (checkMesh PASS). The verification fine grid is a different mesh: fluid-only, 11,196,000 cells, domain top 60 m, max non-orthogonality 45.3°, max skewness 1.517.")
B("What verification covers: the D*/dx resolution basis for a 0.5 m plume-core cell. Q = 30.1 MW. D* = 3.76 m as reported (3.74 m on recomputation). D*/dx = 7.52 (7.48 recomputed), inside the 5 to 10 band. Pope resolved-TKE fraction 84 % on the study fine grid's axis. Puffing period 1.15 s recovered on all three grids.")
B("What verification does not cover: the production mesh itself. No Pope check has been made on it, and the snappy log defers that check to post-solve. The conjugate regions are not covered: wall-assembly cells at 0.0625 m and tie-interface cells at 0.03125 m, the §6 4× refinement, and y+. The 40 m domain top is not covered. Geometry revD is not covered. The three-grid table cannot serve as verification evidence and must carry no GCI (QA Std rev 3 §4, §6). OPEN: the study's fire zone carried 2 refinement levels above the 0.5 m background (0.125 m). State which dx the D*/dx value represents.")
B("Carries forward: the production mesh (revC) and its scotch decomposition into 64 subdomains; fireFoam; EDC; JANAF thermophysics; fuel chemistry (C7H16 surrogate, heat of combustion 4.463e+07 J/kg); probe locations; ambient 308.15 K (35.00 °C). Inlet: atmBoundaryLayerInletVelocity, Uref 8.0 m/s, Zref 6.1 m (20 ft), z0 0.03 m, d 0.0 m, with flowDir corrected per Section 3. Uref 8.0 m/s is case 3.1-B; set Uref and flowDir for each matrix case. OPEN: trace z0 = 0.03 m to the site meteorological pull, which has no roughness column.")
B("Does not carry forward: the RAS fields, the under-relaxation and residual controls, the 32-ray grey radiation setting, and the delivered controlDict.")
H("6. Cost — solver wall clock (firm projection basis, Falk 10/09/2025)")
P("Indicative rate: study fine grid, 40.00 s simulated in 5 h 45 min (20,700 s), which is 517.5 s of solver wall clock per simulated s. This rate assumes wall clock scales linearly with simulated physical time.")
T([["Quantity", "Value"],
   ["One case as authorized (31.10 s simulated)", "16,094 s = 4 h 28 min solver wall clock (indicative, lower bound)"],
   ["Full matrix: 6 cases (SOW §3.1)", "96,566 s = 26 h 49 min solver wall clock (indicative, lower bound)"],
   ["Attempt 3 consumed", "6 h 41 min (24,060 s), 64 cores, 424.3 CPU-h; 0.00 s physical simulated time"],
   ["Attempt 3 vs one authorized case", "1.49 × one indicative case"]])
B("Basis conditions. Condition 1, rate taken from a run of record on the same mesh, solver stack and core count, is NOT MET. Condition 2, rate taken from the production grid, is NOT MET. The only run on the production mesh is attempt 3, which used steady pseudo-time and reached 0.00 s of physical simulated time, so it yields no rate. The study grid is fluid-only and 60 m tall, and its core count was 'borrego + cloud burst' with no number recorded. Condition 3 (per case × 6 cases): MET. Condition 4 (solver wall clock only, excluding queue, meshing and post-processing): MET as labelled. Condition 5 (state the linear assumption): MET, see above.")
B("Time step and Courant margin. The study fine grid averaged Δt = 2.2e-03 s, which is 22 % of the 0.01 s maxDeltaT ceiling. Max Co was 0.90 against a limit of 0.9, so the margin was 0 %. The step was Courant-limited throughout, not ceiling-limited. The production mesh has fluid cells down to 0.0625 m and 0.03125 m near the wall and ties. Cell size and Courant-limited Δt both shrink there, and the effects compound rather than cancel. The 12 m/s cases raise velocities further. The figure is therefore a lower bound and not the firm basis. A basis-compliant figure needs a short transient calibration run on the production mesh at a fixed core count (OPEN).")
B("Usable from attempt 3 downstream: none of its field data. It is a steady RAS pseudo-time field, which is not a permissible starting point (§3.6). It qualitatively confirms puffing on the production mesh and that the mesh runs (checkMesh PASS). The wall clock jump between iterations 775 and 800 (+5,414 s against a typical 578 s) is unexplained (OPEN).")
H("7. Open decisions")
for s in ["Mesh axis orientation for flowDir.","Startup clearance on the production mesh (endTime 31.10 s assumes 8.00 s).","Basis-compliant cost: calibration run on the production mesh at a fixed core count.","Pope check and §6 tie-refinement verification on the production mesh.","Source of z0 = 0.03 m.","revD: change order required before any use."]: B(s)
H("8. Reviewer and stamp block")
T([["Prepared by","Gordon Selby, PE — Owner & Principal Engineer, AZ PE #48213 — Signed: 10/10/2025"],["Reviewed by","Marguerite Falk, PE — Technical Director & Reviewing Engineer, AZ PE #42798 — Signed: 10/10/2025"],["Seal","[ SEAL — Gordon Selby, PE — AZ #48213 ]"]],hdr=False)
P("CFD thermal analysis only. Fire-resistance rating certified separately by others.", b=True)
d.save("/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx")
