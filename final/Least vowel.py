"""least vowel"""

def main():
    """main"""

    x = input().split()
    vowel = "aeiou"
    clean_x = []
    count_list = []
    for i in x:
        clean = ""
        for c in i:
            if c.isalpha():
                clean = clean + c

        if clean != "":
            clean_x.append(clean)

    for i in clean_x:
        vowel_count = 0
        for z in i.lower():
            if z in vowel:
                vowel_count += 1
        count_list.append(vowel_count)

    min_vowel = min(count_list)

    result = []
    for ic in range(len(clean_x)):
        if count_list[ic] == min_vowel:
            result.append(clean_x[ic])


    print(" ".join(result))

main()
