'''class'''
counts = {}
while True:
    line = input()
    if line == "END":
        break
    year = line[0:2]
    faculty = line[2:4]
    key = (year, faculty)
    counts[key] = counts.get(key, 0) + 1
sorted_keys = sorted(counts.keys())

current_year = None

for key in sorted_keys:
    year, faculty = key
    count = counts[key]
    faculty_int_str = str(int(faculty))
    if year != current_year:
        print(f"{year} {faculty_int_str} {count}")
        current_year = year
    else:
        print(f"-- {faculty_int_str} {count}")
