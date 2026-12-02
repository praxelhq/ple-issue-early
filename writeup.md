ec0f65da75fb27a9cc78221ad9911443347e4024

On the wind-design task, Sonnet spent 37,958 generated tokens getting as far as a workbook and a drawing. The script that would deliver them sat unexecuted. The grader received no ZIP and awarded zero. Opus, running the same initial harness, delivered five files and earned 0.219. It had a different problem. The roof moved farther than the design allowed.

In one trial per setting, the revised Sonnet run delivered a ZIP with five files and scored 0.125. Revised Opus also delivered all five and scored 0.189. I counted the contents by opening the ZIP; the exporter counts the archive as one file. Checking that the recipient can open the work addresses one failure. Checking whether the roof works is a different job.

### Where the roof design went wrong

A roof diaphragm carries horizontal loads to the walls. A reviewer needs to follow that path from the governing wind pressure through the roof model to the reactions at the walls. Brian Vandenburgh and John Lawson, both licensed structural engineers, show that sequence in their worked wind example. They establish loads, calculate diaphragm shear, examine openings and chords, then check deflection. Their example uses a timber roof. I use their review sequence here. The benchmark's steel-deck properties come from its own project records. [WoodWorks, pp. 8–21](https://www.woodworks.org/wp-content/uploads/DE-Panelized-Roof-Wind.pdf)

The initial Opus run found a conflict between a drawing and a later survey and used the surveyed height. Its handoff identified a connection carrying 18.7 kips against 14.0 kips of capacity. It reported 0.661 inches of roof displacement against a 0.55-inch limit. The verifier found a maximum of 0.712 inches and paid zero for cost optimization. An independent review would reconcile the governing load case, check that the wall reactions balance the applied lateral load, and recalculate displacement from the deck actually listed in the issued workbook. The agent acknowledged reopening two parts of the package. The drawing, PDF and register went out without that last check.

Sonnet reported that its mesh-convergence example agreed within tolerance and that a stiffer deck could address the failing checks. Neither finding got a design into the recipient’s hands. A saved calculation, a feasible design and a delivered drawing set are three different pieces of evidence.

### What changed in the harness

The harness extracts explicit output destinations from the brief before the first model call. The model can add filenames as it discovers them. At 25% of the working allowance the harness reopens the declared files and asks for a usable first issue. At 72% it repeats the read-back and asks the model to trace one governing quantity to its source. If a file still fails at the limit, the revised harness gives the model up to three more turns with tools, capped at 1,800 generated tokens per turn. A ZIP tool assembles the named finished files and reopens the archive before replacing the previous draft. Application-only tasks use the supplied application tools to check state.

The initial harness also had reminders, but its working limit took away the tools needed to issue a late package. The revised Opus trace shows the ZIP tool at step 27 of 31. The revised Sonnet package also contains all five files. Its trace shows no call to the ZIP tool. Its last message was just four words about working on drawings. The grader scored the files. On a second matched task, the electrical device takeoff, Opus scored 0.208696 with both harnesses. The wind gain on Sonnet and the flat takeoff result are individual runs. The data do not isolate the effect of any one change.

Claude Opus 5.5 spotted a simpler problem in its review of the first harness. The agent could save `draft.xlsx`, register `draft.xlsx`, and certify it even though the client had asked for another filename. In 12 constructed work orders, relying on the model's list caught one of eight incomplete deliveries. Keeping explicit destinations from the brief caught six. Both approaches accepted the four correct deliveries. The two remaining misses used phrasing the matcher did not recognize.

I also planted seven faults in workbook handoffs. An existence check caught two, a nonempty-file check caught three, and checking the workbook archive caught six. Every check accepted a workbook claiming that a 4 kW load running for six hours used 24,000 kWh. Multiplication gives 24 kWh. That is why the second prompt asks for a physical check. Whether the model performs it well still needs to be graded.

### Public development results

| Setting | Tasks measured | Mean reward | Mean on matched tasks | Median generated tokens |
| --- | ---: | ---: | ---: | ---: |
| Opus 5.5 | 13/29 | 0.134 | 0.133 | 33,637 |
| Sonnet 5.5 | 3/29 | 0.042 | 0.042 | 24,774 |

Both rows use the revised harness. The matched column uses the same 3 tasks for both models. Full-set scoring assigns zero to missing tasks; on that basis the submitted Opus runs earned 0.060 across all 29. Opus covered 13/29 tasks and Sonnet 3/29. Counting its missing tasks as zero gives Sonnet 0.004. The comparison uses two models in the same Claude family and one trial per task and setting.

Figure 3 accounts for every task. Among 7 measured Opus zeros, 5 exported no files and 2 exported at least one. A file count alone cannot establish why the grader denied credit. The organizer’s published Pi reference provides a check on that interpretation: its mean was 0.491 across 29, and two of its four zeros contained readable files. In the mechanical routing task, the revised Opus run spent 6,268 generated tokens. It reported that the drawings were scanned and that its task environment had no OCR tool. It produced a reconciliation note, while the grader required a working model-generation script. No such script was exported. A direct way to test that failure would be to give the same model a rendered drawing crop and score the resulting geometry. The reference used different agent code. [Organizer reference](https://github.com/physical-engineerings-last-exam/submission-template/tree/22c26a93a9e4974b16e4351faab0e860ff9fb24f)

### What the compute bought

Figure 2 plots each solver run against its generated tokens. The initial wind runs took 1,092 seconds on Opus and 525 on Sonnet. Sonnet generated 3,688 more tokens and shipped no package. The working allowance is 32,000 generated tokens or 60 turns. This is a soft limit checked between model replies. A reply can add up to 8,192 tokens before the harness sees the new total. The delivery turns and final summary are counted in the reported totals. Among revised trials the largest measured total was 45,116.

| Matched Opus task | 16k allowance: reward / generated tokens | 32k allowance: reward / generated tokens |
| --- | ---: | ---: |
| wind-diaphragm-shear | 0.000 / 18,260 | 0.189 / 33,637 |
| data-center-site-model | 0.000 / 18,120 | 0.000 / 24,964 |

On the wind task, about 18,000 generated tokens bought no graded package. Roughly 34,000 bought partial credit. On the site model the score stayed at zero at both allowances. These are two points per task. They locate a delivery threshold on one trial and leave the plateau and the value of further spending unresolved.

### Reproduce the run

The submission targets `google-cloud/claude-opus-5-5` at medium reasoning effort. Development used personal Anthropic endpoints through a local adapter. Check-based tasks used the supplied validators; rubric and hybrid tasks used Claude Opus 5.5 where a judge was needed. Solver token figures exclude grading. The harness extends Google's Apache-licensed custom sample. I used development release 0.4.7 and competition-kit commit `5cf736f8b6e6f28eea71cae52de0c3bedaa88fa2`. The repository includes the grader-facing files and the kit manifest. [Competition kit and commands](https://ple-bench.com/competition/guide)
