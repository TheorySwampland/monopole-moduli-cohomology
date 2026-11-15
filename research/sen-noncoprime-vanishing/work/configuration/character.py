"""Exact hook multiplicity in ordered configurations in R^3.

Run with uv run work/configuration/character.py --maximum 24 --output <path>.
Only the standard library is needed. The program uses the cycle-index identity
of Hersh--Reiner, Theorem 2.17, followed by the exterior-character specialization.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path


def mobius(n: int) -> int:
    value = 1
    prime = 2
    while prime * prime <= n:
        if n % prime == 0:
            n //= prime
            value = -value
            if n % prime == 0:
                return 0
            while n % prime == 0:
                n //= prime
        prime += 1
    return -value if n > 1 else value


Polynomial = dict[tuple[int, int], Fraction]


def product(
    left: Polynomial, right: Polynomial, maximum: int, exterior_maximum: int
) -> Polynomial:
    result: defaultdict[tuple[int, int], Fraction] = defaultdict(Fraction)
    for (n1, a1), c1 in left.items():
        for (n2, a2), c2 in right.items():
            if n1 + n2 <= maximum and a1 + a2 <= exterior_maximum:
                result[n1 + n2, a1 + a2] += c1 * c2
    return {key: value for key, value in result.items() if value}


def hook_table(maximum: int, exterior_maximum: int, block_maximum: int):
    # F = product_l (1-p_l)^(-A_l(u)),
    # A_l(u) = (1/l) sum_{r|l} mu(r) u^(l/r).
    # Substitute p_l = x^l (1-(-t)^l). Store log(F) by its u degree.
    logarithm: list[Polynomial] = [{} for _ in range(block_maximum + 1)]
    for block in range(1, block_maximum + 1):
        coefficient: defaultdict[tuple[int, int], Fraction] = defaultdict(Fraction)
        for divisor in range(1, maximum // block + 1):
            mu = mobius(divisor)
            if not mu:
                continue
            cycle = block * divisor
            for power in range(1, maximum // cycle + 1):
                n = cycle * power
                for selection in range(min(power, exterior_maximum // cycle) + 1):
                    a = cycle * selection
                    sign = (-1) ** ((cycle + 1) * selection)
                    coefficient[n, a] += Fraction(
                        mu * sign * comb(power, selection), cycle * power
                    )
        logarithm[block] = {
            key: value for key, value in coefficient.items() if value
        }

    # If F = exp(sum_b L_b u^b), then b F_b = sum_m m L_m F_(b-m).
    series: list[Polynomial] = [{(0, 0): Fraction(1)}]
    for block in range(1, block_maximum + 1):
        coefficient = defaultdict(Fraction)
        for m in range(1, block + 1):
            term = product(
                logarithm[m], series[block - m], maximum, exterior_maximum
            )
            for key, value in term.items():
                coefficient[key] += Fraction(m, block) * value
        series.append({key: value for key, value in coefficient.items() if value})

    def multiplicity(n: int, block: int, exterior: int) -> int:
        if exterior < 0 or exterior >= n:
            return 0
        # The permutation module is 1 + V_n, so divide by (1+t).
        answer = sum(
            (-1) ** (exterior - a) * series[block].get((n, a), Fraction())
            for a in range(exterior + 1)
        )
        if answer.denominator != 1 or answer < 0:
            raise ArithmeticError((n, block, exterior, answer))
        return int(answer)

    return multiplicity


def calculate(maximum: int) -> dict:
    exterior_maximum = max(3, (maximum - 1) // 2)
    block_maximum = max(3, exterior_maximum // 2 + 1)
    multiplicity = hook_table(maximum, exterior_maximum, block_maximum)
    # Independent two-block proof in configuration.md, rather than another
    # implementation of the cycle-index expansion.
    for n in range(3, maximum + 1):
        observed = multiplicity(n, 2, 2)
        expected = 2 * ((n - 1) // 2) - 1
        if observed != expected:
            raise ArithmeticError(("two-block formula", n, observed, expected))
    if multiplicity(3, 2, 1) != 1 or multiplicity(3, 1, 1) != 1:
        raise ArithmeticError("triple-cluster representation mismatch")
    strict = []
    critical = []
    for n in range(2, maximum + 1):
        for exterior in range((n - 1) // 2 + 1):
            target = 2 * n - 2 - exterior
            row = {
                "d": n,
                "a": exterior,
                "base_degree": target,
                "multiplicity": 0,
            }
            if target % 2 == 0:
                block = n - target // 2
                row["block_count"] = block
                row["multiplicity"] = multiplicity(n, block, exterior)
            else:
                row["reason"] = "odd base degree"
            if 2 * exterior < n - 1:
                strict.append(row)
            elif 2 * exterior == n - 1:
                critical.append(row)
    result = {
        "formula": "H^(2j)(Conf_d(R3)) tensor exterior^a standard S_d invariants",
        "maximum_d": maximum,
        "validation": {
            "two_block_formula_checked_d": [3, maximum],
            "triple_standard_multiplicities_checked": True,
        },
        "strict_cutoff": strict,
        "critical_cutoff": critical,
        "triple_critical_radial_channel": {
            "H2_tensor_V": multiplicity(3, 2, 1),
            "H4_tensor_V": multiplicity(3, 1, 1),
        },
    }
    if maximum >= 6:
        result["six_cluster_curvature_chain"] = [
            {
                "base_degree": 6,
                "a": 3,
                "dimension": multiplicity(6, 3, 3),
                "retained_by_cutoff": False,
            },
            {
                "base_degree": 8,
                "a": 2,
                "dimension": multiplicity(6, 2, 2),
                "retained_by_cutoff": True,
            },
            {
                "base_degree": 10,
                "a": 1,
                "dimension": multiplicity(6, 1, 1),
                "retained_by_cutoff": True,
            },
        ]
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximum", type=int, default=24)
    parser.add_argument("--output", type=Path)
    argument = parser.parse_args()
    if argument.maximum < 3:
        parser.error("--maximum must be at least 3")
    result = calculate(argument.maximum)
    encoded = json.dumps(result, indent=2) + "\n"
    if argument.output:
        argument.output.write_text(encoded)
        nonzero = [row for row in result["strict_cutoff"] if row["multiplicity"]]
        print("First nonzero strict-cutoff term:", nonzero[0] if nonzero else None)
        print("Positive strict-cutoff rows:", len(nonzero))
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
