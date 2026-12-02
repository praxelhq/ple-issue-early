I've written the superseding memo. It reverses the earlier memo: the Screen D (minimum-load) test now passes, and the recommended disposition is **advance without a Study Agreement**. The memo is complete except for signatures, so it isn't ready to file yet.

**Why the earlier memo is wrong:** it failed the screen against a minimum load of 1.1 MW. In the AMI export that figure is a single 15-minute reading at 03:45 on 03/23/2025, sitting between readings of about 3.9 MW and 3.6 MW. The supplemental review procedure (SRP-3 Rev 3 §4) says the overnight minimum "shall NOT be used" and requires the 10:00–16:00 daytime minimum instead. The earlier memo also used a window that wasn't whole calendar months (06/24/2024–06/24/2025) and 60-minute intervals where the feeder data is 15-minute. It gave no interval count either.

**Recomputed result:**
- **Data:** the 12 most recent complete calendar months, 07/01/2024 to 06/30/2025. That is 35,040 fifteen-minute readings with no gaps; 8,760 of them fall in the 10:00–16:00 window.
- **Daytime minimum:** 2,400 kW, at 11:30 on 02/12/2025. The requested 1.8 MW is below it with 600 kW of margin, so the screen passes.
- **Exclusions:** none. I found no outage, load-transfer or switching record for feeder ALN-214 in the DER Program records as of 07/14/2025, so no intervals qualify for exclusion.
- **Sensitivity:** the result passes under every alternative I checked. Dropping the odd 2,400 kW reading gives 2,418 kW. Shifting the window an hour for daylight saving gives the same 2,400 kW. Even the earlier memo's 60-minute averaging gives 2,604 kW. Every month's daytime minimum is above 1,800 kW (monthly table in the appendix).

The procedure requires the earlier memo to be superseded when the two bases disagree, and this memo does that. Because the earlier memo is countersigned, the memo says to flag it as superseded and add a cross-reference on its cover rather than edit its text. It also lists the follow-up steps:
- remove the failed-screen flag on ALN-214;
- withdraw the Study Agreement recommendation and notify the applicant;
- file the memo by 07/21/2025 (five business days).

**Open items to resolve before or at filing (none changes the pass):**
1. **Signatures:** the reviewer and Meera Vellanki lines are left blank for signing.
2. **Application number:** neither the earlier memo nor the 07/14/2025 active or on-hold queue reports show a PXA number for Bramwick Commons. Its status in the queue should be confirmed and the number added.
3. **Two unexplained one-interval dips:** the 1,100 kW and 2,400 kW readings have no outage or switching record. I kept the 2,400 kW one, which is the conservative choice. AMI or Distribution Planning should confirm what they were.
4. **Other screens:** this memo decides only Screen D, the one the earlier memo's failure rested on. The records show no other DER of 500 kW or more, existing or queued, on ALN-214. There is no planning study, short-circuit data or substation reverse-power data on file for screens B, C and E. If those screens are not already on record, they still need to be done; if any turns out inconclusive, the procedure sends the application to a Study Agreement on that screen.
5. **Possible conflict between standards:** the interconnection standard (DIS-01 Table 3-1) lists a system impact study as the path for 1–5 MW projects. I read that as the default when a project doesn't clear review, because DIS-01 §4 and SRP-3 §2(b) both allow supplemental review for this size. That interpretation should be confirmed.

Files are in /filesystem/out:
- Bramwick_Commons_Screen_Memo.docx