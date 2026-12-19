#!/usr/bin/python3
"""Module for calculating the minimum operations to reach n H."""


def minOperations(n):
    """Calculate the fewest operations needed to result in exactly n H.

    Args:
        n (int): target number of H characters.

    Returns:
        int: minimum number of operations, or 0 if impossible.
    """
    if not isinstance(n, int) or n < 2:
        return 0

    operations = 0
    divisor = 2

    while n > 1:
        while n % divisor == 0:
            operations += divisor
            n //= divisor
        divisor += 1

    return operations
