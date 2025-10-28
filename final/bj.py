'''bj'''
def main():
    '''bj'''
    n = int(input())
    total_score = 0
    ace_count = 0
    for _ in range(n):
        card_str = input()
        if card_str == 'A':
            total_score += 1
            ace_count += 1
        elif card_str in ('J', 'Q', 'K'):
            total_score += 10
        else:
            total_score += int(card_str)
    best_score = total_score
    for _ in range(ace_count):
        if best_score + 10 <= 21:
            best_score += 10
        else:
            break
    print(best_score)
main()
