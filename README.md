# Public development measurements

One row in `measurements.csv` represents the first measured trial for each task, model and harness setting. A measured zero is included. A run that the kit could not grade is absent. For a full-set mean, sum measured scores and divide by 29. The matched comparison takes the intersection of tasks measured under both models.

`input`, `cached` and `output` are the solver token counters reported by the official competition kit. Cached tokens are included in input. `seconds` measures elapsed time. Runs used different hosts, so elapsed-time differences can include host and endpoint effects. `files` counts the files exported for the grader. A ZIP with five entries counts as one file.

The initial harness is `b507633c8075b20f297568def57f0babd1133837`. The revised harness is `b44f8f05c3f8829ae04aabfe425d627dd0c0d4d9`. The 16k variant is `845d9da4489de1751ba242b6842ac95bf8547e50`, and the drawing variant is `69301666a00797d8e929c43aa650f436450683e3`. Sonnet uses the same solver with the model endpoint and entry name changed. The two JSON files contain the constructed handoff tests reported in the writeup.

The source and official grader-facing artifacts for the Kaggle entry are on the default branch. The code and instructions for running the benchmark are available in the [competition kit](https://github.com/google-research/ple/tree/5cf736f8b6e6f28eea71cae52de0c3bedaa88fa2).
