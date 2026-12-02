035327ac4b4d0eff764ee3d1cc0c88dea438528c

On the wind-design task, Sonnet spent 37,958 generated tokens getting as far as a workbook and a drawing. The script that would deliver them sat unexecuted. The grader received no ZIP and awarded zero. Opus, running the same initial harness, delivered one ZIP containing five files and earned 0.219. It had a different problem. The roof moved farther than the design allowed.

In one trial per setting, the revised Sonnet run delivered a ZIP with five files and scored 0.125. Revised Opus also delivered all five and scored 0.189. Checking that the recipient can open the work addresses one failure. Checking whether the roof works is a different job.

### Where the roof design went wrong

A roof diaphragm carries horizontal loads to the walls. A reviewer needs to follow that path from the governing wind pressure through the roof model to the reactions at the walls. Brian Vandenburgh and John Lawson, both licensed structural engineers, show that sequence in their worked wind example. They establish loads, calculate diaphragm shear, examine openings and chords, then check deflection. Their example uses a timber roof. I use their review sequence here. The benchmark's steel-deck properties come from its own project records. [WoodWorks, pp. 8–21](https://www.woodworks.org/wp-content/uploads/DE-Panelized-Roof-Wind.pdf)

The initial Opus run found a conflict between a drawing and a later survey and used the surveyed height. Its handoff identified a connection carrying 18,700 pounds of force against a capacity of 14,000. It reported 0.661 inches of roof displacement against a 0.55-inch limit. The verifier found a maximum of 0.712 inches and paid zero for cost optimization. An independent review would reconcile the governing load case, check that the wall reactions balance the applied lateral load, and recalculate displacement from the deck actually listed in the issued workbook. The agent acknowledged reopening two parts of the package. The drawing, PDF and register went out without that last check. [Wind package and verifier measurements](https://github.com/praxelhq/ple-issue-early/blob/study-results/wind-audit.json)

Sonnet reported that its mesh-convergence example agreed within tolerance and that a stiffer deck could address the failing checks. Neither finding got a design into the recipient’s hands. A saved calculation, a feasible design and a delivered drawing set are three different pieces of evidence.

### What changed in the harness

The harness extracts explicit output destinations from the brief before the first model call. The model can add filenames as it discovers them. At 25% of the working allowance the harness reopens the declared files and asks for a usable first issue. At 72% it repeats the read-back and asks the model to trace one governing quantity to its source. If a file still fails at the limit, the revised harness gives the model up to three more turns with tools, capped at 1,800 generated tokens per turn. A ZIP tool assembles the named finished files and reopens the archive before replacing the previous draft. Application-only tasks use the supplied application tools to check state.

The initial harness also had reminders, but its working limit took away the tools needed to issue a late package. The revised Opus trace contains the ZIP helper at step 27 of 31. The revised Sonnet package also contains all five files. It used a shell command at step 25. The command wrote a Python script importing `zipfile`, and its output listed the five archive members. The dedicated ZIP helper never appears in that trace. On a second matched task, the electrical device takeoff, Opus scored 0.209 with both harnesses. Sonnet had only a revised takeoff trial and scored zero despite exporting a file. In the single wind trials, Sonnet gained 0.125 and Opus lost 0.030 after the revision. A single trial cannot distinguish a repeatable effect from run-to-run variation.

An independent Claude Opus 5.5 code review caught a filename error in the first harness. The agent could save `draft.xlsx`, register `draft.xlsx`, and certify it even though the client had asked for another filename. In 12 constructed work orders, relying on the model's list caught one of eight incomplete deliveries. Keeping explicit destinations from the brief caught six. Both approaches accepted the four correct deliveries. The two remaining misses used phrasing the matcher did not recognize.

I also planted seven faults in workbook handoffs. An existence check caught two, a nonempty-file check caught three, and checking the workbook archive caught six. Every check accepted a workbook claiming that a 4 kW load running for six hours used 24,000 kWh. Multiplication gives 24 kWh. That is why the second prompt asks for a physical check. Whether the model performs it well still needs to be graded.

### Public development results

| Setting | Tasks measured | Mean reward | Matched mean | All 29, missing = 0 | Median generated tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Opus 5.5 | 29/29 | 0.264 | 0.264 | 0.264 | 28,086 |
| Sonnet 5.5 | 21/29 | 0.205 | 0.205 | 0.148 | 24,774 |

Both rows use the revised harness. I stopped the Sonnet sweep to reserve the remaining development budget for the target model and final checks. The matched column uses the same 21 tasks for both models. On the paired tasks Opus scored higher 11 times, Sonnet 2 times, and they tied 8 times. Of the Opus wins, 6 used a rubric and 5 used checks alone. Opus 5.5 also judged rubric and hybrid tasks, so judge preference could affect those comparisons. The comparison covers two models in the same Claude family, with one measured trial per setting.

In the paired footing-settlement trials, both models spotted that the original check omitted the settlement that develops as water drains from compressed clay. Both recommended keeping the issue open. Sonnet delivered a memo and scored 0.387 on 20,088 generated tokens. Opus spent 34,695, left its memo-building script unexecuted and scored 0.000. The early-issue reminders still let an agent spend its last turn writing about a file it had never made.

The repository includes 25 of the 29 measured Opus exports. The kit packaged original benchmark records inside 4 application snapshots, so I kept those task exports private (backfeed-energization-reply, permission-to-operate-memo, pre-application-capacity-response, solar-witness-test-package). Giving every task absent from the repository a zero, the published trials account for a local mean of 0.193 across 29. The study branch includes the separately issued document from each of these tasks, with its original file hash. The organizers grade the committed submission files independently. The capacity response scored 0.231 after the kit retried grading the same deliverables. It counts as one solver trial.

The landscape revision earned 0.844. Opus recognized that a county comment number looked like a drawing-sheet number, then identified the sheets and irrigation calculations affected by the change. On the estimate check (0.522), its handoff rebuilt the old bond amount before pricing the correction. Reproducing the old total gives the reviewer a check on the calculation method.

On the solar witness-test package, the agent reported downloading the issued document from the client’s file store and comparing it byte for byte with its local copy. It earned 0.373. The organizer’s published Pi run earned zero on the same named task. A byte match checks delivery. It tells the engineer nothing about whether the test plan covers the right equipment. [Published reference results](https://github.com/physical-engineerings-last-exam/submission-template/blob/22c26a93a9e4974b16e4351faab0e860ff9fb24f/artifacts/manifest.json)

Figure 3 accounts for every task. Among 12 measured Opus zeros, 10 exported no files and 2 exported at least one. File counts include application-state records alongside authored deliverables. A count alone cannot establish why the grader denied credit. The organizer’s Pi agent averaged 0.491 across 29 tasks. Two of its four zeros contained readable files. In the mechanical routing task, the revised Opus run spent 6,268 generated tokens. It reported that the drawings were scanned and that its task environment had no OCR tool. It produced a reconciliation note, while the grader required a working model-generation script. No such script was exported. The reference used different agent code. [Organizer reference](https://github.com/physical-engineerings-last-exam/submission-template/tree/22c26a93a9e4974b16e4351faab0e860ff9fb24f)

### What the compute bought

Figure 2 plots each solver run against its generated tokens. The initial wind runs took 1,092 seconds on Opus and 525 on Sonnet. Sonnet generated 3,688 more tokens and shipped no package. The revised wind trials took 398 and 434 seconds respectively. Host and endpoint differences limit that timing comparison. The working allowance is 32,000 generated tokens or 60 turns. This is a soft limit checked between model replies. A reply can add up to 8,192 tokens before the harness sees the new total. The kit also counts the delivery turns and a separate tool-free summary. The summary is another model call subject to the per-call limit. Among revised trials the largest measured total was 45,942.

For this comparison I halved the revised harness’s working token allowance and kept the same model, turn limit and delivery checks. Each cell is one trial.

| Matched Opus task | 16k allowance: reward / generated tokens | 32k allowance: reward / generated tokens |
| --- | ---: | ---: |
| wind-diaphragm-shear | 0.000 / 18,260 | 0.189 / 33,637 |
| data-center-site-model | 0.000 / 18,120 | 0.000 / 24,964 |

On the wind task, about 18,000 generated tokens bought no graded package. Roughly 34,000 bought partial credit. On the site model the score stayed at zero at both allowances. The organizer’s Pi agent scored 1.000 on that task with 280,691 generated tokens, about eleven times the 24,964 in our full-allowance trial. A full point was attainable on the site task. How much of the difference came from compute is still open because Pi also used a different solver. [Published site-model trace](https://github.com/physical-engineerings-last-exam/submission-template/blob/22c26a93a9e4974b16e4351faab0e860ff9fb24f/artifacts/data-center-site-model/trajectory.json)

Two allowances on two tasks give too little evidence to estimate the return on a larger budget. For scale, 168 hidden runs at the measured Opus median would generate about 4.7 million solver tokens. That projection excludes repeated input and assumes the hidden tasks resemble the measured development tasks.

I tested the drawing explanation on both routing tasks with the same Opus model and allowance. A separate harness exposed the original raster sheet or a cropped area to the model. On the first task, generated tokens rose from 6,268 to 36,996. The agent reported transcribing levels and clearances, then hitting its output limit twice while writing the generator. The original stub remained. On the offset layout, it wrote part of the building geometry but never wrote the service routes. Both trials still earned zero. The next experiment I would run is to issue a small, executable model first and add one service route per edit. [Drawing experiment code](https://github.com/praxelhq/ple-issue-early/tree/69301666a00797d8e929c43aa650f436450683e3)

### Reproduce the run

The submission targets `google-cloud/claude-opus-5-5` at medium reasoning effort. Development used the Anthropic API through a local adapter. Check-based tasks used the supplied validators. Rubric and hybrid tasks used Claude Opus 5.5 where a judge was needed. Solver token figures exclude grading. The harness extends Google's Apache-licensed custom sample. I used development release 0.4.7 and competition-kit commit `5cf736f8b6e6f28eea71cae52de0c3bedaa88fa2`. The default branch includes the graded files and manifest. The study branch contains the per-task measurements and constructed tests. [Measurements](https://github.com/praxelhq/ple-issue-early/tree/study-results) · [Competition kit](https://ple-bench.com/competition/guide)
