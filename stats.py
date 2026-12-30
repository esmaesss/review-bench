def mean(values):
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def median(values):
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return (ordered[mid] + ordered[mid + 1]) / 2


def moving_average(values, size):
    if size < 1:
        raise ValueError("size must be positive")
    return [mean(values[i:i + size]) for i in range(len(values) - size)]
