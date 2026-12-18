"""CLI: demo | fuse <file.json> | grafico [out.svg] | serve | --version."""
import json
import sys

from .core import DEMO, chart_svg, compute
from .server import serve


def show(r):
    print("ARA 2006 — Self-Driving Sensor Lab (demo, 2026-12-18)")
    print("verdict:", r["verdict"])
    for mt in r["metrics"]:
        suffix = f' {mt["unit"]}' if mt["unit"] else ""
        print(f'- {mt["key"]}: {mt["value"]:.2f}{suffix}')
    print("warnings:", ", ".join(r["warnings"]) if r["warnings"] else "none")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara2006 1.0.0")
        elif cmd == "demo":
            show(compute(DEMO))
        elif cmd == "fuse":
            if len(args) < 2:
                print("usage: ara2006 fuse exemplo/entrada.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                show(compute({**DEMO, **json.load(fh)}))
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(chart_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | fuse <file.json> | grafico [out.svg] | serve | --version", file=sys.stderr)
            return 2
    except Exception as exc:  # noqa: BLE001
        print(str(exc), file=sys.stderr)
        return 1
    return 0
