The memo was not produced: /filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx does not exist. My later attempts to write the build script failed because the calls were too large, and I ran out of turns. The only file written is a scratch draft at /tmp/memo_a.py. It holds the Purpose, Documents Reviewed and Basis of Review text and is not a deliverable. Nothing has been issued, so nothing below has been read back from a file.

My analysis is finished, and the memo should say the following.

**Disposition:** NOT VERIFIED. Item 048 should stay **Open**.

**Proposed register response (A. Vance, 07/20/2026):** "Rev.1 as supplemented by Rev.2 (KE-L-2026-0713) NOT VERIFIED against KGI-2024-0417 Rev.2 and the groundwater log through 06/28/2026. The undrained clay strength, anchor bond zone, toe stability and the effects of pumping on built Block B work are not demonstrated. The 08/10/2026 excavation, sheet driving, anchor drilling and relief-well pumping are not released."

**Basis applied:** The current revision is Rev.1 read together with Rev.2, as Rev.2's supersession table directs. Soil values come from the geotechnical report (GIR), which the Design Basis Memorandum (DBM, Section 9) says controls in any conflict:
- water table El. 742.0
- confined head El. 738.0
- clay from El. 738.0 to El. 720.0, normally consolidated, undrained strength (su) 900–1,100 psf
- 19 rounds of readings through 06/28/2026 confirm these levels.

The stability criterion is FS ≥ 1.5 with resistance taken at 0.9 of dead load (DBM 6.2). The settlement limit is 1.0 in total and 0.5 in differential (Spec 31 20 00, Art. 3.6).

**Findings, checked by independent calculation:**
1. **Toe embedment fails (R2.4).** It relies on su = 1,400 psf, but the GIR (Section 6.3) gives 900–1,100 psf.
   - With su = 1,100 psf: net passive pressure 1,294 psf, resisting moment 191,350 ft-lb/ft, FS 0.81. At 900 psf, FS is 0.31.
   - The check also leaves out the net water pressure below subgrade: 16 ft × 62.4 = 998 psf. With that included, even su = 1,400 gives FS 0.96.
2. **Anchors (R2.5).** Geometrically, the 24 ft bond zone runs from El. 736.9 to El. 728.7, which is entirely within the clay. The 20 psi bond stress was chosen for dense sand and gravel (Rev.1, Sections 10.1 and 10.4).
   - The anchor load credits passive resistance that isn't there. With su = 1,100 the anchor load becomes about 89.4 kips per anchor, not 56.2, and FS drops to 1.21 even at 20 psi.
   - There is no creep-test criterion.
   - Lock-off at 42.2 kips conflicts with the 75 kips in Rev.1 Section 13.1, which is shown as still in force.
3. **Bending (R2.6).** The 62.4 kip-ft/ft figure reproduces exactly, but only with the understated anchor reaction of 8,803 lb/ft. At 14,003 lb/ft the moment is about 137 kip-ft/ft, above the 121 allowed. The deflection estimate (R2.7) of 1.3 in has no working shown.
4. **Base heave (R2.2).** FS 1.60 at a controlled head of El. 726.5 is arithmetically correct. However, the stop-work trigger at El. 727.0 allows FS 1.48. The trigger needs to be at or below El. 726.9.
5. **Supersession table.** Its section titles don't match Rev.1's actual numbering. It leaves in force Rev.1's dry-case overturning check (Section 8), Section 12, Section 13.1 items 2, 3 and 5, monitoring "per 31-DW-A", and assumption 14.3(a).
6. **Other record conflicts.**
   - The sheet toe at El. 719.5 penetrates the clay into very dense gravel (blow counts of 50+ per 6 in), with no driving analysis. This contradicts Register Item 006 and 31-DW-A, which describe a cutoff toed at El. 722.0.
   - The pumping system has no sealed dewatering design. 31-DW-A Article 1.2 excludes Block B.
   - Deep piezometer B-04 lies inside the excavation footprint, so its casing runs through the clay plug and must be grouted shut first.
   - S-101 Rev.4 places the pit within the Block B mat and pile area (grids H–L / 3–5). That contradicts Rev.1's claims (Sections 4.4 and 12.3) that no structures are within the zone of influence. The anchors reach about 46 ft horizontally behind the wall.

**Effect on the permanent work already built at Block B:** Lowering the confined head by 11.5 ft increases effective stress by 718 psf at the base of the clay and about 359 ps