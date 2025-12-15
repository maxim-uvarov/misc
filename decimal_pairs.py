#!/usr/bin/env python3
"""
Analyze repeating two-digit patterns in decimal expansions of fractions.
"""

from decimal import Decimal, getcontext
from collections import Counter

# Set precision high enough to get accurate 8 decimal digits
getcontext().prec = 50


def get_decimal_digits(numerator: int, denominator: int, num_digits: int = 8) -> str:
    """Extract the first `num_digits` digits after the decimal point."""
    result = Decimal(numerator) / Decimal(denominator)
    # Convert to string and extract decimal part
    str_result = str(result)

    if '.' not in str_result:
        return '0' * num_digits

    decimal_part = str_result.split('.')[1]
    # Pad with zeros if needed, or truncate
    return decimal_part[:num_digits].ljust(num_digits, '0')


def extract_pairs(digits: str) -> list[str]:
    """Extract all consecutive two-digit pairs from a string of digits."""
    return [digits[i:i+2] for i in range(len(digits) - 1)]


def analyze_fractions(num_range: range, denom_range: range) -> Counter:
    """Analyze all fractions and count two-digit pair frequencies."""
    pair_counter = Counter()

    for numerator in num_range:
        for denominator in denom_range:
            if numerator >= denominator:
                # Skip if result >= 1 (we want fractions < 1)
                continue

            digits = get_decimal_digits(numerator, denominator)
            pairs = extract_pairs(digits)
            pair_counter.update(pairs)

    return pair_counter


def main():
    print("Analyzing decimal pair patterns...")
    print("Numerator range: 1-100")
    print("Denominator range: 2-100")
    print("Decimal precision: 8 digits")
    print("-" * 50)

    # Analyze fractions
    pair_counts = analyze_fractions(range(1, 101), range(2, 101))

    # Show results
    print(f"\nTotal pairs analyzed: {sum(pair_counts.values())}")
    print(f"Unique pairs found: {len(pair_counts)}")

    print("\n" + "=" * 50)
    print("TOP 20 MOST COMMON PAIRS:")
    print("=" * 50)
    for rank, (pair, count) in enumerate(pair_counts.most_common(20), 1):
        print(f"{rank:2}. '{pair}' → {count:,} occurrences")

    print("\n" + "=" * 50)
    print("TOP 20 LEAST COMMON PAIRS:")
    print("=" * 50)
    for rank, (pair, count) in enumerate(pair_counts.most_common()[-20:], 1):
        print(f"{rank:2}. '{pair}' → {count:,} occurrences")

    # Show some example fractions for the top pair
    top_pair = pair_counts.most_common(1)[0][0]
    print(f"\n" + "=" * 50)
    print(f"EXAMPLE FRACTIONS CONTAINING '{top_pair}':")
    print("=" * 50)

    examples = []
    for num in range(1, 101):
        for denom in range(2, 101):
            if num >= denom:
                continue
            digits = get_decimal_digits(num, denom)
            if top_pair in digits:
                examples.append((num, denom, digits))
            if len(examples) >= 10:
                break
        if len(examples) >= 10:
            break

    for num, denom, digits in examples:
        print(f"  {num}/{denom} = 0.{digits}")


if __name__ == "__main__":
    main()
