#!/usr/bin/python3
"""Rainwater retention module."""


def rain(walls):
    """Compute total retained water between walls.

    Args:
        walls: list of non-negative integers (wall heights).

    Returns:
        Integer total of water units retained.
    """
    if not walls or len(walls) < 3:
        return 0

    left = 0
    right = len(walls) - 1
    left_max = 0
    right_max = 0
    total = 0

    while left < right:
        if walls[left] < walls[right]:
            if walls[left] >= left_max:
                left_max = walls[left]
            else:
                total += left_max - walls[left]
            left += 1
        else:
            if walls[right] >= right_max:
                right_max = walls[right]
            else:
                total += right_max - walls[right]
            right -= 1

    return total
