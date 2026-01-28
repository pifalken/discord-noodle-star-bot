from typing import Final

__all__ = ["GAMBLE_MULTIPLIER_CDF"]

GAMBLE_MULTIPLIER_CDF: Final[tuple[tuple[int, float], ...]] = (
    (20, 0.01),
    (5, 0.34),
    (7, 0.67),
    (8, 1.00),
)
