"""One honest wallet line, the day after payday."""

import os

PAYDAY = 1860
SPENDING = (
    ("$925 rent", 925),
    ("$289 '40%-off' shoes", 289),
    ("$174 ramen for six coworkers", 174),
    ("$286 electric", 286),
    ("$75 in your cousin's wedding envelope", 75),
)


def remaining():
    return PAYDAY - sum(amount for _label, amount in SPENDING)


def build_line():
    items = ", ".join(label for label, _amount in SPENDING)
    # Split the final item with "and" for a natural spoken rhythm.
    head, sep, tail = items.rpartition(", ")
    if sep:
        items = f"{head}, and {tail}"
    return (
        f"Yesterday I held ${PAYDAY:,}. Then {items}. "
        f"I now hold ${remaining()} and one ramen loyalty stamp."
    )


def validate(line):
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1 to 200 characters, got {len(line)}")
    if remaining() < 0:
        raise ValueError("spending exceeds payday")
    return line


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def write_entry(line):
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(line)
        return fallback
    return path


def main():
    line = validate(build_line())
    write_entry(line)
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
