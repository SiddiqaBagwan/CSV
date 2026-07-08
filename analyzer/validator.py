def count_missing(lines):
    missing = 0

    for row in lines[1:]:
        values = row.strip().split(",")

        for value in values:
            if value == "":
                missing += 1

    return missing


def count_duplicates(lines):
    seen = set()
    duplicates = 0

    for row in lines[1:]:
        row = row.strip()

        if row in seen:
            duplicates += 1
        else:
            seen.add(row)

    return duplicates

def Reread(lines,Region):

    for row in lines[1:]:
        data=row.strip().split(",")

        if data[0].lower()==Region.lower():
            return data
        
    return None