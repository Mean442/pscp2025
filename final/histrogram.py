'''main'''
import string
def build_histogram(freq):
    '''main'''
    remainder = freq % 5
    full_chunks_count = freq // 5
    chunk = "-----"
    full_part_list = [chunk] * full_chunks_count
    full_part_str = "|".join(full_part_list)
    if not remainder:
        return full_part_str
    remainder_str = "-" * remainder
    if full_chunks_count > 0:
        return full_part_str + "|" + remainder_str
    return remainder_str

def main():
    '''main'''
    s = input()
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    for char in string.ascii_lowercase:
        if char in counts:
            freq = counts[char]
            hist_str = build_histogram(freq)
            print(f"{char} : {hist_str}")
    for char in string.ascii_uppercase:
        if char in counts:
            freq = counts[char]
            hist_str = build_histogram(freq)
            print(f"{char} : {hist_str}")
main()
