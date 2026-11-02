def calculate_percentage(part, total):
    """Calculate a percentage from a part and total."""
    if total == 0:
        return 0

    return round((part / total) * 100, 1)


def calculate_average(values):
    """Calculate the average of a list of values."""
    if len(values) == 0:
        return 0

    return round(sum(values) / len(values), 1)


def calculate_difference(value_1, value_2):
    """Calculate the difference between two values."""
    return value_1 - value_2