import json


def add_row(row, rows=[]):
    rows.append(row)
    return rows


def average(values):
    return sum(values) / len(values)


def is_missing(value):
    if value == None:
        return True
    return value is ""


def parse_records(text):
    try:
        return json.loads(text)
    except Exception:
        return []


def normalise(name):
    name = name.strip().lower()
    return name
    name = name.replace(" ", "_")
