"""Recognize explicit output destinations in the client's own instructions."""

import re

DESTINATION = re.compile(
    r"""(?ix)\b(?:save|write|export|deliver|submit|produce|create|return)\s+
    (?:(?:the|your|a|an)\s+(?:final\s+)?(?:workbook|file|model|report|memo|results?|drawing|document|package)\s+)?
    (?:(?:as|at|to|in)\s+)?(?:the\s+file\s+)?
    (?:`([^`\n]+)`|"([^"\n]+)"|'([^'\n]+)'|([./\w-]+\.\w{1,8}))
    """
)
FILE = re.compile(r"[^\n<>|*?]+\.[A-Za-z][A-Za-z0-9]{0,7}$")


def requested_paths(instruction):
    paths = []
    for match in DESTINATION.finditer(instruction):
        path = next(value for value in match.groups() if value)
        if FILE.fullmatch(path) and not path.startswith(("~", "http:", "https:")):
            paths.append(path)
    return list(dict.fromkeys(paths))
