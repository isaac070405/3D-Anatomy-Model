"""Command line: anatomy-cardiovasc figures | build | data-path | blender-script."""
import argparse
import runpy
import sys
from pathlib import Path

from .network import DATA_FILE


def _figures(args):
    from .figures import REGISTRY
    nums = args.only or sorted(REGISTRY)
    bad = [n for n in nums if n not in REGISTRY]
    if bad:
        print(f"unknown figure number(s) {bad}; choose from {sorted(REGISTRY)}", file=sys.stderr)
        return 2
    out = Path(args.out)
    for n in nums:
        print(f"figure {n}: {REGISTRY[n].NAME}")
        for p in REGISTRY[n].run(out, data=args.data, png=not args.no_png):
            print("  wrote", p)
    return 0


def _build(_args):
    """Regenerate the graph JSON from the generator (overwrites the packaged data file)."""
    runpy.run_module("anatomy_cardiovasc_network.build_centerline", run_name="__main__")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="anatomy-cardiovasc", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("figures", help="write the figures (1 graph layout, 2 flow Sankey, 3 hierarchy, 4 evidence map, 6 GLB mesh, 7 radius profiles)")
    f.add_argument("--only", type=int, nargs="+", metavar="N", help="figure numbers, default all")
    f.add_argument("--out", default="figures", help="output folder (default ./figures)")
    f.add_argument("--data", default=None, help="graph JSON (default: the packaged aorta_centerline.json)")
    f.add_argument("--no-png", action="store_true", help="skip PNG copies of the Plotly figures (they need kaleido and Chrome)")
    f.set_defaults(fn=_figures)
    b = sub.add_parser("build", help="regenerate aorta_centerline.json from the generator"); b.set_defaults(fn=_build)
    d = sub.add_parser("data-path", help="print the packaged graph JSON path"); d.set_defaults(fn=lambda _: print(DATA_FILE) or 0)
    s = sub.add_parser("blender-script", help="print the path of the Blender curve import script")
    s.set_defaults(fn=lambda _: print(Path(__file__).parent / "blender" / "import_curves.py") or 0)
    args = ap.parse_args(argv)
    return args.fn(args)
