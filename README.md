# Issue early

An engineering agent can spend its entire allowance reading drawings and leave the next engineer with an empty folder. This harness asks for a usable first issue while there is still time to revise it. It runs Claude Opus 5.5 at medium reasoning effort.

The agent records the requested deliverables and keeps explicit destinations from the client's brief. A quarter of the way through its working allowance it gets a reminder to issue a draft. At 72% it turns to verification. The allowance is 32,000 generated tokens or 60 completed model turns, whichever comes first. One in-flight call can cross a threshold. The harness reopens declared files at both reminders. If a file is still missing at the limit, the agent gets up to three delivery turns with a 1,800-token ceiling per turn. It can run its assembly script or create and test a ZIP in one tool call. The ZIP tool replaces the previous draft only after the new archive passes its read-back.

The file check runs in the task environment. It can catch an empty file, a truncated Office archive or a Python syntax error. It will accept a well-formed workbook with a bad formula. For that reason the verification prompt asks for a quantity to be traced back to its governing source. That part depends on the model. Application-only tasks use the provided tools to confirm state.

This study variant adds a raster drawing viewer to the same agent. It can inspect an entire sheet or a crop using the pinned Pillow dependency and the model’s image input.

## Reproduce

Clone the official evaluation kit next to this repository. Use Docker, obtain dataset access and configure the model endpoint as described in the [competition guide](https://ple-bench.com/competition/guide). From the kit directory, run the following with the path to this repository.

```sh
uv run python -m kit check ../ple-issue --env-file local.env
uv run python eval/run.py ../ple-issue --env-file local.env
uv run python -m kit artifacts ../ple-issue
```

The entry extends Google's Apache-licensed custom OpenAI-compatible sample and task bridge. The registered-output tool, destination matching, file checks and working allowance are implemented in this repository. [Upstream kit](https://github.com/google-research/ple/tree/5cf736f8b6e6f28eea71cae52de0c3bedaa88fa2)
