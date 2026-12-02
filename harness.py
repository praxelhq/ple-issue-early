"""Attach a declared delivery list and an independent read-back to the PLE sample."""

import json
import shlex
from pathlib import Path

import agent
import taskbridge
from outputs import requested_paths


GUIDE = """
Before issuing work, use register_outputs to record the individual files the client
expects. List final file paths, not input files, scratch files, or directories.
If the work is entirely in an application or in your reply, use an empty list.
Add newly discovered outputs as you work. Produce usable work early.
For each decision that depends on a quantity, identify its governing source and
unit. For the most consequential one, check an independent physical relation,
dimension, or source against the value in the issued artifact. For an application
action, read its state back. Identify unresolved issues plainly in your handoff.
Start with the latest applicable revision. Locate the constraint that could
invalidate the design. Build the smallest useful issue first, then spend the
remaining effort on the decision with the largest consequence if it is wrong.
The working allowance is about 32,000 generated tokens or 60 model turns.
"""

SCHEMA = agent.tool(
    "register_outputs", "Record additional final files requested by the client.",
    ["paths"], paths={"type": "array", "items": {"type": "string"}},
)
PROBE = Path(__file__).with_name("handoff.py").read_text()


class HandoffAgent(agent.Agent):
    workflow_guide = GUIDE

    def __init__(self, session):
        super().__init__(session)
        self.tools.append(SCHEMA)
        self.paths = list(dict.fromkeys(self.path(p) for p in requested_paths(session.instruction)))
        self.registered = False
        self.generated = 0
        self.turns = 0
        self.phase = 0

    async def record(self, reply):
        self.turns += 1
        if reply.usage:
            self.generated += reply.usage.completion_tokens or 0
        else:
            self.generated += len(reply.text + json.dumps(reply.calls)) // 4
        await super().record(reply)

    def work_limit(self):
        used = max(self.generated / 32000, self.turns / 60)
        if used >= 1:
            return "The working allowance is used up."
        phase = 2 if used >= 0.72 else int(used >= 0.25)
        if phase > self.phase:
            self.phase = phase
            instruction = (
                "Issue a usable first version now if one does not exist. Mark open decisions."
                if phase == 1 else
                "Use the remaining work for verification. Reopen the issued work, trace one governing value to its source, and correct material discrepancies."
            )
            self.messages.append({"role": "user", "content": instruction})
        return ""

    async def run_tool(self, name, args):
        if name != "register_outputs":
            return await super().run_tool(name, args)
        paths = args.get("paths")
        if (not isinstance(paths, list) or len(paths) > 128 or
                not all(isinstance(p, str) and p.strip() and len(p) <= 2048
                        and "\x00" not in p for p in paths)):
            return "Provide an array of individual output filenames (up to 128)."
        self.paths = list(dict.fromkeys([*self.paths, *(self.path(p) for p in paths)]))
        self.registered = True
        return f"Registered {len(self.paths)} output files."

    async def handoff_problem(self):
        if not self.registered and not self.paths:
            return "Record the requested file paths with register_outputs first."
        if not self.paths:
            return ""
        command = shlex.join(["python3", "-c", PROBE, *self.paths])
        left = self.session.time_left()
        timeout = min(25, max(1, int(left - 2))) if left is not None else 25
        try:
            result = await self.session.exec(command, timeout)
            if result.get("exit_code") != 0:
                return "The independent read-back did not finish. Check the outputs manually."
            failures = json.loads(result["output"])
        except (taskbridge.TaskError, ValueError, KeyError):
            return "The independent read-back was unavailable. Inspect the outputs yourself."
        return ("The output check found " + json.dumps(failures, ensure_ascii=False)
                if failures else "")

    async def finish(self, why):
        left = self.session.time_left()
        if self.paths and (left is None or left > 8):
            problem = await self.handoff_problem()
            if problem:
                why += " Your final summary should identify these unverified outputs. " + problem
        return await super().finish(why)


async def solve(session):
    return await HandoffAgent(session).run()
