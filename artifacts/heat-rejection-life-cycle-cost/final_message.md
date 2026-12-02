I have not delivered anything. `output/submission.zip` does not exist, so there is nothing to grade yet. None of the schedule drawings, calculation workbooks, `constraint_register.csv` or `design_basis.md` were written. My last two attempts to run the assembly step never ran because the tool calls were malformed, and I ran out of turns.

**What exists (scratch files in `/tmp/w`, not delivered):**
- **`model.py`:** the plant simulation.
  - Climate statistics and the 180 scenario bins from the 26,527 Phoenix FM-15/FM-16 observations.
  - The simulation basis's moist-air property routines and the YorkCalc variable-speed tower model with its clamps.
  - The chiller and pump power models.
  - The saturated-exit water balance.
  - The cost analysis: 3 % discount rate, 26-year study period with 1 year of construction, electricity factor 15.335, water factor 21.777, non-fuel factor 16.906.
- **`search.py`:** design search and checks. It covers siting and framing zones, structural load, cell flow limits, the design point, the redundancy case and the cycles limit. The cycles limit uses the treatment programme's minimum scaling index of 5.60 and the silica cap of 150/16.
- **`write.py`:** writes the drawing and workbook for each plant. It is untested and crashes when a plant's search result list is empty.

**Key numbers computed so far (not checked against any independent source):**
- Design wet bulb 80 °F (1 % value of 75 °F plus 5 °F).
- Redundancy wet bulb 81 °F (0.4 % value of 76 °F plus 5 °F).
- 99.6 % dry bulb 41 °F, so no basin heater is required.
- Mean station pressure about 97.26 kPa.
- Life-cycle cost of the basic design: CUP $5.89 M, ANNEX $7.90 M, LAB $8.07 M.
- One partial LAB candidate: 3 × CTX-0900-H at 2,100 gpm, life-cycle cost $7.77 M (about $0.30 M net savings), cycles of concentration 4.13.

**Unresolved:**
- The CUP and ANNEX searches found no design that passed every check. They may need the 4- or 6-cell options and adjusted flows, or some of my constraints may be too strict.
- The roof-area clearance rule, the closed-form equilibrium pH and the 26-year study period are my own interpretations.

To deliver, the next step is to make `write.py` skip empty search results, run it, write the register and design basis, and zip them to `output/submission.zip`.