I ran out of allowance before packaging, so **`output/submission.zip` was never created**. Nothing is at the graded path. All seven files exist, but only in a scratch folder, `/tmp/w/out/`:
- `disposition_register.csv`
- `sheet_index.csv`
- `revision_log.csv`
- `issue_plan.csv`
- `continuation_sheet.md`
- `constraint_register.xlsx`
- `design_basis.md`

To deliver, zip those seven files flat into `/filesystem/dc_structural__eor_revision__blind/output/submission.zip`. I did not reopen the finished files, did not run the 16-word licensing check, and did not record the outputs with `register_outputs`.

**Main results (from my own cost script; not checked against the grader):**

| | BP-2 (already advertised) | BP-3 (not yet advertised) |
|---|---|---|
| Issue state | Amendment; this is the only lawful option | Corrections made before advertisement; no change number, no continuation sheet |
| Change number | 0003 (two amendments already issued) | none |
| Review window and deadline | 15-day backcheck before the 28 Sep bid opening: 13 Sep 2026 | 30 days before the 9 Nov advertisement (the CO memo date controls): 10 Oct 2026 |
| Delivered PDF files | 3, each under 50 MB, discipline sets kept whole | 2 |
| Production days / days late | 14 days / 1 day late ($2,740) | 12 days / 0 days late |
| Added sheets | M-503, S-202 | A-402, M-502 |
| Comments not incorporated | EOR-2-011 | EOR-3-030 |
| Total cost | $57,886.92 | $46,558.66 |
| Simple baseline (non-concur all optional comments) | $78,897 | $50,864 |

- **Markups that cannot drive a change (6):**
  - EOR-2-017 and EOR-3-022: the authors are not on the reviewer roster.
  - EOR-2-019 and EOR-3-020: the markup has no timestamp.
  - EOR-2-021 and EOR-3-012: the markup is only on a superseded print.
- **Already closed:** EOR-2-033 and EOR-3-036 stay closed as elevated from the 60% review.
- **Reference sweep:** the changed sheets and every sheet that calls out a changed view, traced through the callouts drawn on the sheets.
- **BP-2 full revision blocks (eight rows already used):** I chose Option 2 (spill above the block), applied to the whole set, at $1,760. Option 1 (replace the oldest entry) would have cost $3,120.
- **Revision layers:** G-ANNO-REVC and G-ANNO-REVS. FC 1-300-09N paragraph 12-3.3.4 sets the precedence; the Z-ANNO layers in paragraph 12-3.6.1 apply only to record drawings.
- **Title-block defects:**
  - BP-2: S-301, checker is the same person as the drafter; E-501, sealed by a mechanical engineer for electrical work.
  - BP-3: A-501, checker is the same person as the designer; M-101, sealed by an electrical engineer for mechanical work.

**Decisions that could change the score:**
1. **Finish date.** I counted it as production start plus production days. That convention alone causes BP-2's 1 day late and the $2,740. Counting the start day as day one gives zero days late, and the ledger line would then not recompute.
2. **Added sheets** carry no revision mark and no $240 charge.
3. **The two closed-as-elevated comments** carry no non-concurrence charge.
4. **Layers:** a reviewer may read the precedence clause as requiring the Z-ANNO layers for every revision. Cost is unchanged either way.
5. **Ledger accuracy:** the reference graph comes from my automated reading of the sheet drawings and was only spot-checked. Any error in it changes the swept sheets and the ledger.
6. **Paragraph number to check:** ER 415-1-11 paragraphs 6g and 6e(4) are my reading of that document's numbering. The citation check fails if they are wrong.