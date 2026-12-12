# === Stage 53: Подкоманды argparse ===
# Project: ClimbLog
import argparse
import json
from datetime import date


class Route:
    def __init__(self, name, category, length, climb_date):
        self.name = name
        self.category = category
        self.length = length
        self.climb_date = climb_date

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "length": self.length,
            "climb_date": self.climb_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            category=data["category"],
            length=data["length"],
            climb_date=data["climb_date"],
        )

    def __repr__(self):
        return (
            f"Route(name={self.name!r}, category={self.category!r}, "
            f"length={self.length!r}, climb_date={self.climb_date!r})"
        )


def cmd_add(args):
    route = Route(args.name, args.category, args.length, args.climb_date)
    print(f"Added route: {route}")


def cmd_list(args):
    for route in args.routes:
        print(route)


def cmd_show(args):
    route = next(
        (r for r in args.routes if r.name == args.name), None
    )
    if route is None:
        print(f"Route {args.name!r} not found.")
        return
    print(route)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="climblog", description="ClimbLog: a climbing journal"
    )
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new route")
    add_parser.add_argument("name", help="Route name")
    add_parser.add_argument("category", help="Route category")
    add_parser.add_argument("length", type=float, help="Route length in meters")
    add_parser.add_argument("climb_date", help="Date of first ascent, e.g. 2025-01-15")
    add_parser.set_defaults(func=cmd_add)

    list_parser = subparsers.add_parser("list", help="List all routes")
    list_parser.add_argument(
        "--json", action="store_true", help="Output as JSON"
    )
    list_parser.set_defaults(func=cmd_list)

    show_parser = subparsers.add_parser("show", help="Show route details")
    show_parser.add_argument("name", help="Route name to show")
    show_parser.set_defaults(func=cmd_show)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return
    routes = [Route.from_dict(d) for d in args.routes]
    args.routes = routes
    args.func(args)


if __name__ == "__main__":
    main()
