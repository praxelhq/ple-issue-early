I didn't deliver anything. `output/submission.zip` does not exist, either in the project folder or at `/filesystem/output/`. There is no workbook (`conveyance_study.xlsx`) and no study report. My last attempts to write the assembly script and build the zip failed because the tool calls were cut off or malformed, so the work below exists only as unfinished scripts.

**What exists (scratch scripts, not deliverables):**
- `/filesystem/work/p1.py` sets up the pricing basis:
  - **Labor:** loaded rates from wage determination CA20260022 Mod 5, which I took as the governing one under 29 CFR 1.6. Burden is FICA + FUTA + state unemployment + the workers' comp rate for the craft's class code. Lineman comes to $109.18/h.
  - **Equipment:** EP 1110-1-8 Region VII rates with fuel and FOG scaled to the invoiced fuel prices; the line truck and puller are at the rental quote.
  - **Labor units:** P-405 units converted by 67/80, plus the 0.85 puller and bucket-truck factors.
  - **Materials:** waste, the August 2026 PPI ratio (0.9207) and 9.5 % sales tax.
  - **Escalation factor:** 1.0194.
  - **Bond:** the tiered rates from the surety letter.
- `/filesystem/work/p2.py` holds the route geometry, cable sizing and an automatic pulling and manhole-placement routine.

**Provisional engineering results (never put into a deliverable or checked):**
- **Which conveyance types are permitted:**
  - Concrete-encased ductbank (CEDB) is the only type permitted for every site item.
  - Unencased ductbank (UEDB) and direct-buried cable (DBC) are excluded by IEDS Rev 3 §4.2.
  - Directional bore for the whole run (HDD) is excluded by §4.3: bores are for crossings only, and no more than 50 ft past the pavement or channel bank.
  - Overhead (OH) is excluded inside the congested industrial area and the W-3 crane area by §4.1. It may be permitted for C06, and possibly C02 and C04, on routes that leave the congested area. I didn't price those overhead options.
- **Cable sizes:**

| Item | Cable | Sets | Ampacity per set (A) | Pickup setting (A) |
|---|---|---|---|---|
| C01 | 500 kcmil | 2 | 360 | 640 |
| C02 | 350 kcmil | 2 | 280 | 560 |
| C03 | 500 kcmil | 1 | 461 | 400 |
| C04, C06, C07 | 250 kcmil | 1 | — | — |

  - 250 kcmil is the smallest size that withstands the available fault current (14.2–16.5 kA for 0.5 s).
  - C05 (inside MB-1) would need 500 kcmil in rigid or EMT conduit or 350 kcmil in enclosed tray. I haven't checked its route.
- **Routes:**

| Item | Route length (ft) | Manholes |
|---|---|---|
| C01 | 910 | 1 |
| C02 | 1,190 | 1 |
| C03 | 490 | 1 |
| C04 | 1,280 | 1 |
| C06 | 1,970 | 1 |
| C07 | 680 | 1 |

  Roads are crossed by jack-and-bore, the rail spur by jacked rigid steel conduit, channel DC-1 by directional bore, and parking lot P-1 and the CUP-1 yard by reinforced ductbank.

**Not done:** take-offs, costs, the roll-up formulas, the register, the findings, C05 and the report. The profit weights for job size, performance period and subcontracting are guesses. The cover depth, spare-duct rule and manhole spacing limit are not confirmed against UFC 3-550-01.

**Possible errors in the Government documents noted but not written up:**
- The PPI file's series ID (WPU10260332) doesn't match the quote's index (WPU102603).
- The fuel invoice is for deliveries to the contractor's yard, not the jobsite that the RFP's equipment-rate basis names.
- The UFS escalation data tables date from 2025 while the UFS itself is the 2026 edition.

The package needs to be finished: run the scripts, build the workbook and report, and issue the zip.