I ran out of working allowance before building `output/submission.zip`, so there is no deliverable at the required path. As the file stands, the submission scores zero.

Five of the six files are written in `/filesystem/dc_structural__foundation_strategy__blind/output/`:
- `foundation_geometry.json`
- `ground_improvement_plan.json`
- `foundation_schedule.xlsx`, built on the owner's template
- `constraint_register.xlsx`, built on the owner's template with 63 rows, including rows for the cancelled and superseded documents, each marked as set aside
- `foundation_feasibility_matrix.md`

I only read back the opening of the matrix; I did not reopen the other four. `design_basis.md` has not been written. The scripts that produced the files are in `work/` (`design.py`, `design2.py`, `out.py`, `docs.py`).

**Key results**
- **Frost:** the 100-year air-freezing index at the county station (USC00444909, Lincoln VA) is 556 °F-days from the current 1981–2010 product. That is over 500, so under the county's amendment letter footings must bear at least 42 in below grade. The superseded 1951–1980 table gives 416 and was set aside.
- **Sulfate class and concrete by pad:**

| Pad | Sulfate class | Strength (psi) | Max w/cm |
|---|---|---|---|
| CR-P1 | S1 | 4000 | 0.50 |
| CR-P2 | S2 | 4500 | 0.45 |
| CR-P3 | S0 | 4000 | 0.50 |
| CR-P4 | S1 | 4000 | 0.50 |
| CR-P5 | S0 | 5000 | 0.40 (the F3 freeze-thaw class governs) |
| CR-P6 | S2 | 4500 | 0.45 |

- **Factors of safety on bearing:** 3.5 at P1, P2, P3 and P6; 3.0 at P4; 2.5 at P5.
- **Allowable bearing:** I took the least of three methods (Terzaghi, Meyerhof, Brinch Hansen) with the groundwater correction.
- **Settlement:** limits are 1 in total and 1/500 angular distortion between adjacent units. I designed to 0.95 in and to 90% of the distortion limit, using the layered elastic method the settlement RFI sets out.
- **Ground improvement:** piers are 30 in diameter with a stress concentration ratio of 10 (the FHWA ground-modification manual's value for rigid footings). Area replacement ratio is at least 0.33, treatment depth 8–25 ft, top-of-pier stress at most 18,000 psf, and stiffness modulus per pad from the subcontractor's test results.
- **Programme:** P1, P2, P4 and P6 are improved with 2 rigs, so mobilisation is $80,000. P3 and P5 are spread footings only. Total campus cost is about $449,654.

| Pad | Spread only | Improved (excl. mobilisation) |
|---|---|---|
| CR-P1 | $227.8k | $88.7k |
| CR-P2 | $269.2k | $91.9k |
| CR-P4 | $62.8k | $49.3k |
| CR-P6 | $215.1k | $86.7k |

P4 alone would not justify half a rig ($20,000) for a $13.5k saving. It is included because the second rig is already mobilised for three pads and can serve a fourth.

**Open issues**
1. **Package not issued:** the zip must be built with the six files at the archive root, after `design_basis.md` is written. It must open with the required JSON block (frost values, per-pad costs and decisions, campus totals, rejected criteria).
2. **Rounding:** the reported bearing pressure is rounded up and the reported allowable is rounded down. Where the design uses up to 99.9% of the allowable (P2-F1), the reported pressure may exceed the reported allowable. This needs checking.
3. **Assumptions not confirmed:**
   - an uplift factor of safety of 1.5;
   - a sliding factor of safety of 2.0;
   - side slopes applied over the full excavation depth when it is deeper than 4 ft;
   - piers laid out on a square grid only;
   - shear capacity taken without the size-effect reduction.
4. **No improved option at P3 and P5:** the search found no improved design there. Those cost figures are spread cost plus one modulus test plus half a mobilisation.
5. **Governing constraint:** every pad is labelled BEARING. Each pad has a foundation above 80% of its allowable, but this was not cross-checked against the grader's 3-in width-reduction test.
6. **No source trace done:** I did not trace a governing value back to its source after issue. The frost depth and the factors of safety were taken directly from the code tables, the county's amendment letter and the air-freezing-index data when the design was built.