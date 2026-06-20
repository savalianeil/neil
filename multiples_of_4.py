#!/usr/bin/env python3
"""Calculate multiples of 4.

Since there are infinitely many multiples of 4, this script generates them
up to a user-specified limit (or count).

Usage:
    python multiples_of_4.py            # multiples of 4 up to 100
    python multiples_of_4.py --max 40   # multiples of 4 up to 40
    python multiples_of_4.py --count 5  # the first 5 multiples of 4
"""

import argparse


def multiples_of_4_up_to(limit):
    """Return all positive multiples of 4 less than or equal to `limit`."""
    return list(range(4, limit + 1, 4))


def first_n_multiples_of_4(n):
    """Return the first `n` positive multiples of 4."""
    return [4 * i for i in range(1, n + 1)]


def main():
    parser = argparse.ArgumentParser(description="Calculate multiples of 4.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--max",
        type=int,
        default=100,
        help="Largest value to consider (default: 100).",
    )
    group.add_argument(
        "--count",
        type=int,
        help="Generate the first N multiples of 4 instead of using --max.",
    )
    args = parser.parse_args()

    if args.count is not None:
        result = first_n_multiples_of_4(args.count)
    else:
        result = multiples_of_4_up_to(args.max)

    print(*result, sep="\n")


if __name__ == "__main__":
    main()
