# === Stage 54: Подкоманды изменения ===
# Project: ClimbLog
import argparse
import sys

def cmd_edit(args, db):
    route = db.get_route(args.name)
    if route is None:
        print(f"Route '{args.name}' not found.")
        return 1
    if args.category:
        route.category = args.category
    if args.length is not None:
        route.length = args.length
    if args.date:
        route.date = args.date
    print(f"Route '{args.name}' updated.")
    return 0

def cmd_delete(args, db):
    route = db.get_route(args.name)
    if route is None:
        print(f"Route '{args.name}' not found.")
        return 1
    db.delete_route(route)
    print(f"Route '{args.name}' deleted.")
    return 0

def cmd_report(args, db):
    if args.name:
        routes = [db.get_route(args.name)]
        routes = [r for r in routes if r]
    else:
        routes = list(db.routes.values())
    if not routes:
        print("No routes to report.")
        return 1
    print(f"{'Route':<20}{'Category':<15}{'Length':>8}{'Date':>12}")
    print("-" * 55)
    for route in sorted(routes, key=lambda r: r.name):
        print(f"{route.name:<20}{route.category:<15}{route.length:>8}{route.date:>12}")
    return 0

def build_parser():
    parser = argparse.ArgumentParser(description="ClimbLog - Climbing journal")
    sub = parser.add_subparsers(dest="command")

    p_edit = sub.add_parser("edit", help="Edit a route")
    p_edit.add_argument("name")
    p_edit.add_argument("--category")
    p_edit.add_argument("--length", type=float)
    p_edit.add_argument("--date")
    p_edit.set_defaults(func=cmd_edit)

    p_delete = sub.add_parser("delete", help="Delete a route")
    p_delete.add_argument("name")
    p_delete.set_defaults(func=cmd_delete)

    p_report = sub.add_parser("report", help="Report routes")
    p_report.add_argument("name", nargs="?")
    p_report.set_defaults(func=cmd_report)

    return parser

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 1
    db = Database()
    return args.func(args, db)

if __name__ == "__main__":
    sys.exit(main())
