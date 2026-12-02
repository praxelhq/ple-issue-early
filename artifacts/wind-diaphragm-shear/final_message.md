I've issued the full package to `output/submission.zip`. All checks I ran pass, and I traced the most important input back to its source. None of it has been run against the grader, which isn't available here.

**Files in the zip:**
- **`lateral_schedule.xlsx`**: the nine required sheets. A scan found no blank cells.
- **`diaphragm_plan.dxf`**: the seven required layers, transverse and longitudinal plans, grid, deck zones, chords and collectors, unit shears at the quarter points, wall reactions, and an "ASD" note on the face.
- **`constraint_register.xlsx`**: 52 rows citing only the current documents (criteria Rev 2, AHJ letter, topographic and wind studies, survey, roof scan, owner's basis of design, the three catalogues, joist schedule, submittal spec). Nothing superseded and nothing from the Hall B study is cited.
- **`calculations.pdf`**: letter portrait, with sections for wind pressures, parapet transfer to the deck, diaphragm reactions, diaphragm shears, chord forces, shear wall loads and design basis.
- **`design_basis.md`**: both required tables, the governing scenario per wall line, eight document conflicts and how I resolved them, and the open decisions.

**Key results (all ASD = 0.6 × strength-level wind):**
- **Wind inputs:** V = 115 mph, topographic factor Kzt = 1.19, ground elevation factor Ke = 0.8670, giving velocity pressure at roof height q_h = 28.74 psf. The parapet pressure at the 36 ft screen wall is 30.31 psf.
- **Analysis check:** my diaphragm model reproduces the criteria's verification example exactly (240 elements / 273 nodes, 185.2 plf, 2.57 kips, 0.1669 in). Mesh convergence on the west wall reaction under W01 is 0.15%, against a 5% limit.
- **Deck:** three deck types, under the owner's cap of four:
  - D20-36/7-4 in zones Z11, Z33, Z41 and Z42;
  - D22-36/7-2 in Z12, Z13 and Z32;
  - D22-36/4-2 in the other five zones.
  
  The highest demand is 87% of capacity, in Z43.
- **Chords and collectors:** line C-E2 needs PL12x1 (21.2 kips); every other line is PL3x3/8.
- **Deflection:** the largest diaphragm deflection is 0.497 in, against the 0.55 in limit. Pier drift is 0.037 in, against 0.84 in.
- **Panels:**
  - 139 deck-to-panel embeds and tie-downs on 15 panels.
  - All base connections pass.
  - Panel E201 governs. My first design failed there (18.2 kips against 14.0), so I enlarged the C-E2 chord and stiffened the Z41/Z42 deck. That brought it to about 12.5 kips.
- **Installed cost:** $227,174, under the $310,000 cap.

**Traced value:** I recomputed q_h independently from the criteria's formula and got the same 28.74 psf. For scenario W01, the applied north–south load of 114.88 kips equals the sum of the W, E and E2 wall reactions.

**Open issues for the Engineer of Record:**
- **Embed count:** I used the largest of 2 per panel, panel length ÷ 8 ft, and panel shear ÷ 4.2 kips. If the 8 ft spacing rule is meant to count both ends (one more embed per panel), cost goes up.
- **Torsion direction:** I took the positive eccentricity as counter-clockwise in plan. Only magnitudes are reported, but the result depends on this choice.
- **Framing stiffness in zone Z22:** I used 17,400 kip/ft for the 4 ft joist spacing there, rather than the 13,920 kip/ft used elsewhere.
- **Deck span:** the joist schedule says joists are at 5 ft but the deck spans 6 ft. I used the catalogue stiffness unadjusted outside Z22.
- **Wall line load:** I applied it as a uniform value per wall line.
- **Ground elevation:** I took it from benchmark BM-2 (3941.02 ft) rather than the finished floor (3940.0 ft). The difference in results is negligible.