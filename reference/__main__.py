"""Small command line interface for the independent reference reader."""
import argparse
import json
import sys
from .fringe import read
from .claim import check_claim
from .interchange import from_json, load_json, to_json
from .regions import scalar, Invalid, Unsupported, Unresolved
from .verify import validate, patterns, compare


def main():
    parser = argparse.ArgumentParser(prog="python3 -m reference", description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    descriptions = {
        "parse": "read a document and check its layout",
        "check": "verify geometry over all real grades",
        "patterns": "enumerate all feasible signatures",
        "at": "report active positions and dimension at a grade",
        "map": "compute projection and rank between ordered grades",
        "compare": "test a shift between matched presentations",
        "claim": "verify a comparison record against two files",
        "format": "rewrite a document in native text",
        "to-json": "export positional polynomial data",
        "from-json": "import a positional JSON companion",
    }
    for action, description in descriptions.items():
        sub = commands.add_parser(action, help=description, description=description)
        sub.add_argument("file")
        if action in ("at", "map"):
            sub.add_argument("point", help="comma-separated rationals, e.g. 1/2,0")
        if action == "map":
            sub.add_argument("target")
        if action == "claim":
            sub.add_argument("source")
            sub.add_argument("target")
        if action == "compare":
            sub.add_argument("other")
            sub.add_argument("epsilon")
        if action == "format":
            sub.add_argument("--dense", action="store_true")
    args = parser.parse_args()
    op = args.action
    if op == "claim":
        passed = check_claim(load_json(args.file), args.source, args.target)
        print(json.dumps({"matched_regions": passed}))
        return 0 if passed else 1
    if op == "from-json":
        sys.stdout.write(from_json(load_json(args.file)).text())
        return 0
    d = read(args.file)

    def point(s):
        return tuple(map(scalar, s.split(",")))

    if op == "format":
        sys.stdout.write(d.text(sparse=not args.dense))
        return 0
    if op == "parse":
        result = {"status": "parsed", "core_version": 1,
                  "language": d.language, "language_version": 1,
                  "parameters": d.parameters, "rows": len(d.rows),
                  "columns": len(d.columns), "nonzeros": len(d.entries)}
    elif op == "to-json":
        result = to_json(d)
    elif op == "check":
        validate(d)
        result = {"status": "verified"}
    elif op == "patterns":
        result = patterns(d)
    elif op == "at":
        result = d.at(point(args.point))
    elif op == "map":
        result = d.between(point(args.point), point(args.target))
    elif op == "compare":
        passed = compare(d, read(args.other), scalar(args.epsilon))
        print(json.dumps({"matched_regions": passed}))
        return 0 if passed else 1
    print(json.dumps(result, indent=2 if op == "to-json" else None))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Invalid as exc:
        sys.exit(f"invalid: {exc}")
    except Unsupported as exc:
        print(f"unsupported: {exc}", file=sys.stderr)
        sys.exit(3)
    except (OSError, Unresolved, RecursionError) as exc:
        print(f"unresolved: {exc}", file=sys.stderr)
        sys.exit(3)
