Gordon, the companion simulation did not validate. Measured against the certified Red Butte test, it predicts endurance 13 min too long. That is outside both our 10 % acceptance limit and the combined uncertainty, so "validated against the certified test" can't go in launch materials. The memo is a Word file, and section 12 is the paragraph for Bianca. No new runs were made.

**Is it the certified assembly?** Yes, through the wall. The run uses geometry revision C (revC). Its cross-section matches the certified one exactly: 50 mm leaves, a 205 mm open cavity, 305 mm overall, siliceous aggregate, and 9-gauge (3.8 mm) galvanized truss ties at 600 mm spacing with 25 mm embedment. That rests on three documents agreeing: Ironwood's certified geometry table (section 1.2, which repeats Red Butte section 2), the revC CAD file, and the dimensioned drawing. Two caveats:
- **Panel size:** the run panel is 1830 mm × 2745 mm, while the test panel was 3050 mm × 3050 mm. The certification only tabulates the through-wall section, but section 7 should mention this.
- **Latest revision:** revD, sent Thursday afternoon, only adds a parapet the test panel didn't have. revC is therefore the right geometry for this comparison, and revD shouldn't be used for it.

**Criterion and the stub:** the single-point criterion (181 °C rise above the 21.0 °C ambient) governs in both the test and the run. The run crosses it at 131 min (130.9 min interpolated), so the S = 131 min in the section 7 stub stands. I traced that time back to the run's output file.

**Experimental value and Bianca's figure:** I adopted D = 118 min from the Red Butte report (section 5.3). Bianca's 129 min can't be used: our procedure (section 6) only accepts a changed value through a reissued Red Butte report with a calibration certificate, and neither exists. TC-6 reading high is expected anyway, because it sits directly over a steel tie course.

**Validation result:**

| Quantity | Value |
|---|---|
| S (prediction) | 131 min |
| D (certified test) | 118 min |
| Error E = S − D | +13 min (predicts longer endurance than measured, the unsafe direction) |
| Uncertainty u_val | ±9 min (8.77 min from the firm defaults) |
| Acceptance limit, 10 % of D | 11.8 min |
| Error against the limit | 13 min > 11.8 min, so not met |
| Error against the uncertainty | 13 min > 9 min, so it counts as a model error |
| Largest prediction that would have passed | 129.8 min (129 min in whole minutes) |

**The two comparisons:**
- **Gap between the two criteria:** 45 min in the test (163 − 118) and 45 min in the run (176 − 131).
- **Governing point above the nine-point mean when the limit is reached:** 85 °C in the test and 91 °C in the run.

Both criteria arrive the same 13 min late, and the tie hot-spot is reproduced to within 6 °C. So the ties are modelled about right, and the delay is in heat transfer through the wall as a whole. The rework belongs there: furnace-side boundary condition, concrete properties, cavity radiation and convection, and unexposed-face losses. Adjusting the ties would break what already agrees. None of this rework has started; there is no rerun anywhere on the file server.

**Rest of Phase 1:** the wildfire cases use the same thermal model of the wall. Their unexposed-face and tie temperature results (Appendix B of the draft) shouldn't be issued until this is fixed, or they must carry the finding. You need to decide whether section 7 goes out with a documented finding or waits for rework before the 11/07/2025 review.

**Wildfire claim:** this exercise tests the model against the standard furnace test only and says nothing about wildfire performance. Closing that gap would take a certified test of the same assembly under a realistic wildfire exposure, plus a wood-frame reference for the comparison claim. Any future comparison must be reported as prediction, test value, signed error and uncertainty, with units.

**Effect of 129 min on the rating:** if it were ever substantiated, 129 min would clear the 120 min two-hour threshold, so the rating could move from 1-hour to 2-hour. Only Ironwood (Marla Kettering, PE) can do that, and only after Red Butte reissues the report. The campaign's 2-hour figure has no basis on file.

**Stamp:** "CFD thermal analysis only. Fire-resistance rating certified separately by others."

**Checklist:**
- **Item 6 (validation reported as error with uncertainty):** close it once section 7 is written from this memo. That closes the reporting form, not the model finding.
- **Item 7 (geometry revision):** stays open. The case log's mesh-build time hasn't been checked against the transmittal record, and revD arrived the afternoon before.
- **Items 2, 3, 4, 5, 9 and 10:** stay open.

**Still open:**
- I read the drawing dimensions by machine-rendering the image, so they need a quick visual check by eye.
- No project-specific uncertainty breakdown is on file, so I used the firm defaults; the outcome doesn't depend on that choice.
- It isn't established that the 10/27/2025 Red Butte test window uses a wildfire-type exposure.

Files are in `output/`:
- `CFDME-2025-041_E119_validation_memo.docx`