def get_summary(lines):
    header = lines[0].strip().split(",")

    rows = len(lines) - 1
    columns = len(header)

    return rows, columns, header