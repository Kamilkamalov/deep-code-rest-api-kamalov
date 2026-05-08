def calculate_stats(values):
    if not values:
        return {
            "min": 0,
            "max": 0,
            "count": 0,
            "sum": 0,
            "median": 0,
        }

    values_sorted = sorted(values)

    count = len(values)
    total = sum(values)

    minimum = values_sorted[0]
    maximum = values_sorted[-1]

    mid = count // 2
    median = (
        (values_sorted[mid - 1] + values_sorted[mid]) / 2
        if count % 2 == 0
        else values_sorted[mid]
    )

    return {
        "min": minimum,
        "max": maximum,
        "count": count,
        "sum": total,
        "median": median,
    }