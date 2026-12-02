I've saved the signed disposition as a Word technical note at **/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx**, dated 10/10/2025. It is a first issue and I did not finish checking it. The file was created (43 paragraphs, 6 tables), but my one read-back of the authorized time-control table failed on a script error of mine. Before you sign, please read the time-control table and the stamp block, and confirm the header and footer match the firm letterhead.

**Attempt 3: rejected, and no fourth steady attempt.**
- **The plateau is the plume puffing, not a solver fault.** For the 3.0 m fire segment the standard formula (f = 1.5·D^(-1/2)) gives 0.87 Hz, a period of 1.15 s.
- **What the run showed:** a period of about 1.15 s, or 0.87 Hz. That is within 0.41 % of the prediction (frequency +0.41 %, period −0.41 %).
- **Treat that match as weak evidence.** Mulshi's period came from iteration count, not real time. The stated 1,150-iteration period is also longer than the roughly 400-iteration plateau it was measured over.
- **A steady solution does not exist for this problem** (Modeling Standard rev 4 §4). Mulshi's three recommendations are rejected. Their third, using the cycle-averaged field as a starting condition, is specifically prohibited (§3.6).

**Non-conforming items in the delivered setup, and what each should be:**
- **Solver mode:** forced steady loop; should be transient with a time step set by the Courant limit.
- **Turbulence:** k-epsilon; should be LES with WALE.
- **Radiation:** 32 rays in one grey band; should be 4 directions and 2 bands split at 2.5 µm.
- **controlDict:** should be replaced with the block below. The delivered controlDict also doesn't match the run (the log stopped at 800 iterations, the file says 2000).
- **Inlet direction:** (−0.500, −0.866, 0) is wrong for wind from 240°. It should be (0.866, 0.500, 0), assuming x = east and y = north.
- **Archived case copied from the high-altitude aero (DryWash) project:** must not be carried forward.
- **Geometry revD:** needs a change order before any use.

**Run I am authorizing:**

| Entry | Authorized | Mulshi delivered |
|---|---|---|
| `startFrom` | `latestTime` | `startTime` |
| `endTime` | 31.10 s | 2000 (iterations) |
| `deltaT` (initial) | 0.001 s | 0.01 |
| `adjustTimeStep` | yes | no |
| `maxCo` | 0.9 | absent |
| `maxDeltaT` | 0.01 s (firm reference dictionary) | absent |
| `writeControl` | `adjustableRunTime` | `timeStep` |
| `writeInterval` | 0.0461 s | 100 (time steps) |
| `writePrecision` | 8 | 6 |

- **Write interval:** 0.0461 s gives 25.05 samples per period. Rounding to 0.0462 s would give 24.99 and fall short of the 25-sample minimum.
- **End time:** 8.00 s of startup plus 20 periods = 31.09 s, rounded up to 31.10 s.

**Mesh and verification:**
- **Mesh:** attempt 3 ran on the revC production mesh: 11,214,862 cells, domain top 40 m, with the wall-assembly regions included. That is not the 11,196,000-cell fluid-only mesh from the three-grid study.
- **What our verification covers:** the plume resolution check for a 0.5 m plume-core cell. The study reports D* = 3.76 m and D*/dx = 7.52; I recompute 3.74 m and 7.48, both inside the 5–10 band. It also covers the 84 % resolved-turbulence (Pope) result on the study's fine grid.
- **What it does not cover:** the production mesh itself, its wall and tie refinement (cells of 0.0625 m and 0.03125 m), the 40 m domain top, or revD.

**What carries forward:**
- **Inlet settings:** atmospheric boundary-layer inlet with reference speed 8.0 m/s at 6.1 m height (case 3.1-B), roughness 0.03 m, d 0.0 m, and flowDir corrected as above.
- **Rest of the case:** the production mesh and its 64-way split, the solver, the combustion model, the thermophysical properties, the fuel chemistry and the probe locations.

**Cost (solver wall clock only):**
- **Figures:** 4 h 28 min for one case as authorized and 26 h 49 min for the six-case matrix. Both use the fine study grid's rate of 517.5 s of wall clock per simulated second (40.00 s in 5 h 45 min), assuming linear scaling with simulated time.
- **The firm basis cannot be met yet.** It requires a rate from a run on the production mesh, the same solver setup and a fix