'''Name of card'''
def main():
    '''name of card'''
    word = input().upper()
    num = {
        "A": "Ace", "J": "Jack", "Q": "Queen", "K": "King",
        "2": "2", "3": "3", "4": "4", "5": "5",
        "6": "6", "7": "7", "8": "8", "9": "9", "10": "10"
    }
    dok = {
        "D": "Diamonds", "H": "Hearts", "S": "Spades", "C": "Clubs"
    }

    if word.startswith("10"):
        n = "10"
        d = word[2]
    else:
        n = word[0]
        d = word[1]

    print(f"{num[n]} of {dok[d]}")
main()
