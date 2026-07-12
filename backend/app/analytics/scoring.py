"""
Scoring utilities for the SEO Intelligence Engine.

This file contains common scoring logic that can be reused
by every analytics module.
"""


KD_LEVELS = [
    (20, "Very Low"),
    (40, "Low"),
    (60, "Medium"),
    (80, "High"),
    (100, "Very High"),
]


def get_label(score: int) -> str:
    """
    Convert a numeric score into a difficulty label.

    Example:
        15 -> Very Low
        37 -> Low
        58 -> Medium
        74 -> High
        91 -> Very High
    """

    if score < 0:
        score = 0

    if score > 100:
        score = 100

    for maximum, label in KD_LEVELS:

        if score <= maximum:
            return label

    return "Very High"