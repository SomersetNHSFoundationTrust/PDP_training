
"""Reusable healthcare metric functions for training examples."""

def calculate_occupancy_rate(occupied_beds: int, available_beds: int) -> float:
    """Return bed occupancy as a percentage."""
    if available_beds <= 0:
        raise ValueError("available_beds must be greater than zero")
    if not 0 <= occupied_beds <= available_beds:
        raise ValueError("occupied_beds must be between zero and available_beds")
    return (occupied_beds / available_beds) * 100


def classify_capacity(occupancy_rate: float, threshold: float = 85.0) -> str:
    """Classify a teaching example using a supplied threshold."""
    if not 0 <= occupancy_rate <= 100:
        raise ValueError("occupancy_rate must be between 0 and 100")
    return "At or above threshold" if occupancy_rate >= threshold else "Below threshold"

