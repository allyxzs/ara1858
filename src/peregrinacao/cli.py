"""Command line: demo | plan <file.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import DEMO_INPUT, grafico_svg, plan
from .server import serve


def main(argv=None):
    args = []
    skip = False
    for arg in (sys.argv[1:] if argv is None else argv):
        if skip:
            skip = False
            continue
        if arg == "--lang":
            skip = True
            continue
        args.append(arg)
    if not args:
        print("usage: ara1858 demo | plan <file.json> | grafico [path] | serve | --version",
              file=sys.stderr)
        return 2
    cmd = args[0]
    if cmd in ("--version", "version"):
        print(f"ara1858 {__version__}")
    elif cmd == "demo":
        print(json.dumps(plan(DEMO_INPUT), ensure_ascii=False))
    elif cmd == "plan":
        if len(args) < 2:
            print("usage: plan <file.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as fh:
            print(json.dumps(plan(json.load(fh)), ensure_ascii=False))
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        serve()
    else:
        print(f"unknown command {cmd!r}", file=sys.stderr)
        return 2
    return 0
