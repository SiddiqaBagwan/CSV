def column_stats(lines, column_index):
    values = []

    for row in lines[1:]:
        data = row.strip().split(",")

        try:
            values.append(float(data[column_index]))
        except:
            pass

    if not values:
        return None

    return {
        "min": min(values),
        "max": max(values),
        "avg": sum(values) / len(values)
    }