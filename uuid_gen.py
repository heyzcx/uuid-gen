#!/usr/bin/env python3
"""Generate UUIDs from the terminal -- zero-dependency Python CLI.

Usage:
    python3 uuid_gen.py                 # one random UUID v4
    python3 uuid_gen.py -n 5            # five UUID v4s
    python3 uuid_gen.py -v 1            # UUID v1 (time-based)
    python3 uuid_gen.py -v 5 -ns dns -name example.com
                                        # UUID v5 (name-based, deterministic)
    python3 uuid_gen.py --no-hyphens    # 32 hex chars, no hyphens
    python3 uuid_gen.py --upper         # uppercase output
"""

import argparse
import sys
import uuid

NAMESPACES = {
    "dns": uuid.NAMESPACE_DNS,
    "url": uuid.NAMESPACE_URL,
    "oid": uuid.NAMESPACE_OID,
    "x500": uuid.NAMESPACE_X500,
}


def build_parser():
    p = argparse.ArgumentParser(
        description="Generate UUIDs (v1/v4/v5) from the terminal."
    )
    p.add_argument("-v", "--version", type=int, choices=(1, 4, 5), default=4,
                   help="UUID version to generate (default: 4)")
    p.add_argument("-n", "--count", type=int, default=1,
                   help="How many UUIDs to generate (default: 1)")
    p.add_argument("-ns", "--namespace", choices=sorted(NAMESPACES),
                   default="dns",
                   help="Namespace for v5 (default: dns)")
    p.add_argument("-name", "--name", default="",
                   help="Name for v5 (required when -v 5)")
    p.add_argument("--no-hyphens", action="store_true",
                   help="Print without hyphens (32 hex chars)")
    p.add_argument("--upper", action="store_true",
                   help="Print in uppercase")
    return p


def make_one(version, namespace, name):
    if version == 1:
        return uuid.uuid1()
    if version == 5:
        return uuid.uuid5(NAMESPACES[namespace], name)
    return uuid.uuid4()


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.count < 1:
        print("error: --count must be at least 1", file=sys.stderr)
        return 2
    if args.version == 5 and not args.name:
        print("error: -v 5 requires --name", file=sys.stderr)
        return 2
    for _ in range(args.count):
        value = str(make_one(args.version, args.namespace, args.name))
        if args.no_hyphens:
            value = value.replace("-", "")
        if args.upper:
            value = value.upper()
        print(value)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
