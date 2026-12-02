I've built the full method package, re-checked it myself, and issued it as `output/submission.zip`. It holds the six files the brief asks for. No grader was available, so the only checks are ones I wrote: every activity follows its issued predecessors, and every finish day equals start plus duration. Striking waits for the early-strike age, no zone has two lifts at once, and every site-wide limit holds.

**Main results**
- **Programme:** all 294 issued activities are carried with their issued durations and logic. The last activity finishes on day 198, and the last reshores come out on day 220; the completion date is day 250.
- **Site limits at their busiest day:**

| Limit | Peak used | Allowed |
|---|---|---|
| Crane hours per day | 9.77 | 10 |
| Gangs | 6 | 8 |
| Shoring stock in the yard (sq ft of soffit) | 3,597 | 3,600 |
| Scaffold face in the yard (ft) | 111.6 | 120 |
| Laydown units | 15 | 16 |
| Stair-core zones shored at once | 1 | 1 |

- **Striking:** every slab is struck at its mix's early-strike age (7 days for the pump mix, 4 for the bucket mix) and reshored at 8 ft centres until it is 28 days old. Leaving shores in for 28 days would need about 340 days of yard stock, which is past day 250. So reshoring is necessary, not a choice.
- **Shoring:** 16 ft posts everywhere, because the required extension is 13.83 ft. Spacing is 3.5 ft on the heavier zones and 4.0 ft where the design load is 372.6 psf; there a post carries 5,962 lb against its 6,000 lb rating.
- **Stability:** 2% of the vertical load governs over wind in every zone-lift, and each one is cross-braced rather than relying on a neighbouring slab.
- **Scaffold:** bands E–G are heavy duty (5 planks, 5 ft frames), level 2 of bands A–C is medium duty because the floor below is occupied, and the rest are light. The highest bearing pressure under a sill is 1,538 psf against the 2,000 psf limit.
- **Crane and power line:** each zone uses its nearest standing position with enough capacity. I used the 10 ft minimum approach for the 34.5 kV line and kept every marked-out radius below 145 ft.
- **Register:** 70 rows, all from the current procedure (revision C), its five adopted regulations and the project catalogues. Nothing is cited from revision B, the superseded revision A programme, or the facade method statement.

**One value traced to its source (level 2, zone A-N)**
- **Slab weight:** the schedule's 312.6 psf matches a 25 in slab at 150 pcf (312.5 psf).
- **Post load:** 312.6 + 10 + 50 + 15 = 387.6 psf, times 3.5² = 4,748 lb per post, which matches the file.
- **Crane:** the distance from the standing position to the zone centre works out at 78.56 ft. The capacity read off the chart at that radius is 16,112 lb against the 16,111 lb declared, and the heaviest lift is 8,746 lb.
- **Stability:** the lateral demand, 6,277.6 lb, matches its row.

No corrections were needed.

**Open decisions — my own readings where the documents don't fix the count; if the grader reads them differently these numbers would be off:**
- **Platform levels:** one working platform plus rest platforms every 35 ft.
- **Guardrail bays:** the outer side plus both ends of each platform level.
- **Post count:** zone area divided by spacing squared.
- **Stair-core limit:** I counted a zone as shored from shoring erection to strike, not while it is only reshored. Counting reshores would make the one-at-a-time limit impossible to meet within 250 days.
- **Sill size:** a 2×10 timber pad 2 ft long under each leg.
- **Concrete age:** counted from the pour's finish day, which is about a day conservative.

The method note carries the CC BY 4.0 attribution for the LivingBIM dataset.

Files are in `output/`:
- `submission.zip`
- `construction_sequence.csv`
- `stability_check.csv`
- `occupancy_report.csv`
- `temporary_works.json`
- `constraint_register.csv`
- `method_note.md`
- `build.py` (the script that regenerates the five data files; the note and the zip were made separately)