"""Attach a declared delivery list and an independent read-back to the PLE sample."""

import json
import shlex
from pathlib import Path

import agent
import taskbridge
from outputs import requested_paths
from drawing import render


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
When an archive is requested, issue the first usable files at its actual path
with issue_zip. Replace that draft as the work improves. A script that could
build the final package still leaves the recipient empty-handed until it runs.
When a source plan or detail is a raster drawing, use view_drawing to see it.
Read the sheet identifier, scale and governing note before transcribing dimensions.
Use a crop for small lettering, and keep confirmed values in your working notes.
"""

SCHEMA = agent.tool(
    "register_outputs", "Record additional final files requested by the client.",
    ["paths"], paths={"type": "array", "items": {"type": "string"}},
)
PROBE = Path(__file__).with_name("handoff.py").read_text()
PACK = Path(__file__).with_name("pack.py").read_text()
ZIP_TOOL = agent.tool(
    "issue_zip", "Create and verify a ZIP from the files actually ready for the recipient.",
    ["path", "members"], path={"type": "string"},
    members={"type": "array", "items": {"type": "object", "required": ["source", "name"],
        "properties": {"source": {"type": "string"}, "name": {"type": "string"}}}},
)
VIEW = agent.tool("view_drawing", "View a raster drawing or a crop. The origin is at the top left.",
    ["path"], path={"type":"string"}, crop={"type":"array","items":{"type":"integer"},
    "description":"Optional [left, top, right, bottom] in thousandths of the full sheet."})


class HandoffAgent(agent.Agent):
    workflow_guide = GUIDE

    def __init__(self, session):
        super().__init__(session)
        self.tools.extend([SCHEMA, ZIP_TOOL, VIEW])
        self.pending_views = []
        self.paths = list(dict.fromkeys(self.path(p) for p in requested_paths(session.instruction)))
        self.registered = False
        self.generated = 0
        self.turns = 0
        self.phase = 0
        self.closing_turns = 0

    async def record(self, reply):
        self.turns += 1
        if reply.usage:
            self.generated += reply.usage.completion_tokens or 0
        else:
            self.generated += len(reply.text + json.dumps(reply.calls)) // 4
        await super().record(reply)

    async def work_limit(self):
        if self.pending_views:
            self.messages.append({"role":"user","content":self.pending_views})
            self.pending_views = []
        used = max(self.generated / 32000, self.turns / 60)
        if used >= 1:
            if self.closing_turns < 3 and self.paths:
                problem = await self.handoff_problem()
                if problem:
                    self.closing_turns += 1
                    self.messages.append({"role": "user", "content":
                        f"{problem} You have {4-self.closing_turns} delivery turns. Use a tool now "
                        "to issue the work you have, including a clearly marked partial package if "
                        "necessary. Run any assembly script that is ready, or use issue_zip. "
                        "Do not start another analysis."})
                    return ""
            return "The working allowance is used up."
        phase = 2 if used >= 0.72 else int(used >= 0.25)
        if phase > self.phase:
            self.phase = phase
            instruction = (
                "Issue a usable first version now if one does not exist. Mark open decisions."
                if phase == 1 else
                "Use the remaining work for verification. Reopen the issued work, trace one governing value to its source, and correct material discrepancies."
            )
            problem = await self.handoff_problem() if self.paths else ""
            self.messages.append({"role": "user", "content": instruction +
                (" Current read-back: " + problem if problem else "")})
        return ""

    def output_limit(self):
        limit = super().output_limit()
        return min(limit, 1800) if self.closing_turns else limit

    async def run_tool(self, name, args):
        if name == "view_drawing":
            if len(self.pending_views) >= 8:
                return "Four views are queued. Read them before requesting another."
            try:
                path = self.path(args["path"])
                encoded, size = render(await self.session.read_file(path),args.get("crop"))
                self.pending_views.extend([
                    {"type":"text","text":f"Source drawing {path}, full size {size[0]} by {size[1]} pixels, crop {args.get('crop') or 'full sheet'}."},
                    {"type":"image_url","image_url":{"url":"data:image/jpeg;base64,"+encoded}},
                ])
                return "Drawing view attached to the next turn."
            except (ValueError, KeyError, TypeError, OSError, taskbridge.TaskError) as exc:
                return f"Could not read drawing: {exc}"
        if name == "issue_zip":
            try:
                target = self.path(args["path"])
                members = [{"name": m["name"], "source": self.path(m["source"])}
                           for m in args["members"]]
                if not 1 <= len(members) <= 128:
                    return "Choose one to 128 individual files."
                command = shlex.join(["python3", "-c", PACK, target, json.dumps(members)])
                result = await self.session.exec(command, 45)
                if result.get("exit_code") != 0:
                    return "Archive creation failed. " + result.get("output", "")[-500:]
                if target not in self.paths:
                    self.paths.append(target)
                return "Issued and reopened " + target + " with members " + result["output"][:2000]
            except (TypeError, ValueError, KeyError, taskbridge.TaskError) as exc:
                return f"Could not issue ZIP: {exc}"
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
