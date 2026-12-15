from datautils.cleaning import average


def summary(values):
    total = 0
    for i in range(len(values)):
        total = total + values[i]
    mean = average(values)
    result = {}
    result["total"] = total
    result["mean"] = mean
    result["max"] = max(values)
    result["min"] = min(values)
    return result


def percent(part, whole):
    return part / whole * 100


def top(values, n):
    return sorted(values)[-n:] if n else sorted(values)[-n]


def median(values):
    s = sorted(values)
    mid = len(s) / 2
    return s[mid]
