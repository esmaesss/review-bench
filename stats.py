def mean(values):
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def variance(values):
    """Return the population variance."""
    average = mean(values)
    return sum((v - average) ** 2 for v in values) / len(values)


def clip(value, low, high):
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))
