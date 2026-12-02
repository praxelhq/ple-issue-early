I have not issued the memo yet. `Thelbridge_Verification_Memo_Item051_BlockC.docx` does not exist, because I ran out of working allowance before running the script that builds it. The full text is written in `/tmp/m/c1.py`, `c2.py` and `c3.py`. Running `python3 /tmp/m/build.py` will fill the template and save the memo to `/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx`. None of it has been run, opened or checked, and I did not register the output.

**Disposition: NOT VERIFIED. Item 051 stays Open.**

What the memo finds:
1. **The clay consolidation was never calculated.** The settlement calculation (CB-GEO-007 Rev.0, Sheet 4) says "Not computed". Its "satisfactory" conclusion rests only on the short-term settlement in the upper sand: 0.90 in total and 0.20 in differential.
2. **Long-term settlement is about five times the limit.** I traced the inputs to the lab report (Cc 0.28, e₀ 0.92, preconsolidation 1,900 psf, 18 ft of clay) and used the calculation's 900 psf stress increase. That gives 5.1–5.4 in of consolidation, or about 6 in with the short-term settlement. The limit is 1.0 in total and 0.5 in differential (Spec 31 20 00 Art. 3.6). My method reproduces the geotechnical report's Table 8-1 figure of 5.9 in at 1,000 psf.
3. **The exceedance holds under every input I checked.**
   - My hand calculation of the existing soil stress in the clay gives 1,685–1,810 psf, not 1,850. Using the lower value still gives 4.5 in.
   - The 900 psf stress increase was taken at a point between footings. Directly under footing F-C6 it is about 1,100 psf.
   - Using the smaller footing on the current drawing, a single footing alone gives about 2.3 in.
   - Only about 14 psf of stress increase fits within the 0.10 in left after the short-term settlement.
4. **The footing geometry conflicts across the record.** The calculation uses footings bearing at El. 740.5, 8.5–10.5 ft square, based on the superseded foundation plan Rev.2. The current detail (S-201 Rev.4) shows 7′-6″ square footings bearing at El. 746.0. The survey records list 10.5 ft × 36 in footings. The engineer of record must confirm the as-built sizes and elevations.
5. **Monitoring matches ongoing clay consolidation.** The worst point has settled 0.61 in, which is 61% of the total limit. Its two-week increment has grown from 0.03 in to 0.07 in. On the lab consolidation rate, half the settlement takes about 1 year and 90% about 4.5 years.
6. **Differential settlement is already 0.22–0.23 in** between adjacent columns about 24 ft apart. That is 44–46% of the 0.5 in limit, and the differential was not analysed at all.
7. **The monitoring record has gaps.** There is no reading after 06/26/2026; one was due about 07/10. The record also shows no notice to the engineer of record, which Article 3.6 requires once settlement is predicted to exceed the limit.

Required before Item 051 can close:
- **Gregory Nash (engineer of record, Calloway Braddock):** a sealed revision of the calculation (Rev.1). It needs a per-footing consolidation analysis using the as-built geometry, differential settlement and settlement over time. Where the limit is exceeded, it needs the written disposition Article 3.6.B requires: either a foundation remedy or a tolerance change the Owner accepts.
- **Kelbrook Geotechnical:** a written review of Rev.1, including confirmation of the existing soil stress and settlement-rate action levels for monitoring.
- **Rowan Bay:** the missing ~07/10 reading and any later ones, readings weekly until the engineer's disposition, and immediate reporting under the spec.
- **Adrian Vance:** written notice to the engineer of record, copied to the Owner, and a hold on any additional load on Block C until the engineer's disposition is issued.

Decisions for you or Rachel Marlbeck:
- Item 051 does not condition the 07/22 Level-3 pour, which is Blocks A and B. Please confirm with Rowan Bay that nothing in that pour or related work adds load to Block C. Under her 07/06 directive, Item 051 should be reported to her as not cleared.
- Whether the Owner would relax the settlement limit is for the Owner and the architect, not a Thelbridge verification call.
- The engineer of record should assess risk to the Block C frame and masonry partitions from the settlement so far.

I did not do my own footing-by-footing stress analysis, because the as-built geometry is unresolved. The memo's figures set a range around the answer; they do not replace the engineer's analysis.