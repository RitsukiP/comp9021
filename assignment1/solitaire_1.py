from itertools import chain
from random import seed, shuffle
from collections import defaultdict, Counter
import unicodedata

# INSERT YOUR CODE HERE
isLost = False      # True when the game is LOST
CARD_DICT = {
    # Hearts
    0: unicodedata.lookup("PLAYING CARD SEVEN OF HEARTS"),
    1: unicodedata.lookup("PLAYING CARD EIGHT OF HEARTS"),
    2: unicodedata.lookup("PLAYING CARD NINE OF HEARTS"),
    3: unicodedata.lookup("PLAYING CARD TEN OF HEARTS"),
    4: unicodedata.lookup("PLAYING CARD JACK OF HEARTS"),
    5: unicodedata.lookup("PLAYING CARD QUEEN OF HEARTS"),
    6: unicodedata.lookup("PLAYING CARD KING OF HEARTS"),
    7: unicodedata.lookup("PLAYING CARD ACE OF HEARTS"),
    # Diamonds
    8: unicodedata.lookup("PLAYING CARD SEVEN OF DIAMONDS"),
    9: unicodedata.lookup("PLAYING CARD EIGHT OF DIAMONDS"),
    10: unicodedata.lookup("PLAYING CARD NINE OF DIAMONDS"),
    11: unicodedata.lookup("PLAYING CARD TEN OF DIAMONDS"),
    12: unicodedata.lookup("PLAYING CARD JACK OF DIAMONDS"),
    13: unicodedata.lookup("PLAYING CARD QUEEN OF DIAMONDS"),
    14: unicodedata.lookup("PLAYING CARD KING OF DIAMONDS"),
    15: unicodedata.lookup("PLAYING CARD ACE OF DIAMONDS"),
    # Clubs
    16: unicodedata.lookup("PLAYING CARD SEVEN OF CLUBS"),
    17: unicodedata.lookup("PLAYING CARD EIGHT OF CLUBS"),
    18: unicodedata.lookup("PLAYING CARD NINE OF CLUBS"),
    19: unicodedata.lookup("PLAYING CARD TEN OF CLUBS"),
    20: unicodedata.lookup("PLAYING CARD JACK OF CLUBS"),
    21: unicodedata.lookup("PLAYING CARD QUEEN OF CLUBS"),
    22: unicodedata.lookup("PLAYING CARD KING OF CLUBS"),
    23: unicodedata.lookup("PLAYING CARD ACE OF CLUBS"),
    # Spades
    24: unicodedata.lookup("PLAYING CARD SEVEN OF SPADES"),
    25: unicodedata.lookup("PLAYING CARD EIGHT OF SPADES"),
    26: unicodedata.lookup("PLAYING CARD NINE OF SPADES"),
    27: unicodedata.lookup("PLAYING CARD TEN OF SPADES"),
    28: unicodedata.lookup("PLAYING CARD JACK OF SPADES"),
    29: unicodedata.lookup("PLAYING CARD QUEEN OF SPADES"),
    30: unicodedata.lookup("PLAYING CARD KING OF SPADES"),
    31: unicodedata.lookup("PLAYING CARD ACE OF SPADES")
}

def play1turn(cards_revealed, cards, rcd, islost):
    # pop 4 cards
    if not cards_revealed:
        if len(cards) >= 4:             # refill 4 cards
            for _ in range(4):
                cards_revealed.append(cards.pop())
        else:                           # pop rest cards
            for _ in range(len(cards)):
                cards_revealed.append(cards.pop())
        rcd.append(tuple(cards_revealed))
        return cards_revealed, cards, rcd, islost
    else:
        # Assign suits to cards
        suits = []
        for x in cards_revealed:
            if x < 8:
                suits.append("H")
            elif x < 16:
                suits.append("D")
            elif x < 24:
                suits.append("C")
            else:
                suits.append("S")
        if len(list(set(suits))) != len(suits):       # has duplication
            counter = Counter(suits)
            dup = [x for x, count in counter.items() if count > 1]
            # update the revealed cards
            if len(dup) >= 2:   # discard all cards
                cards_revealed = []
            else:
                dup_suit = dup[0]
                dup_index = [i for i, s in enumerate(suits) if s == dup_suit]
                # replace 2 cards in lowest index
                if len(cards) >= 2:     # adequate cards
                    cards_revealed[dup_index[0]] = cards.pop()
                    cards_revealed[dup_index[1]] = cards.pop()
                else:
                    for _ in range(len(cards)):
                        cards.pop()
                    cards_revealed = []
            rcd.append(tuple(cards_revealed))

        else:                               # LOST
            islost = True
        return cards_revealed, cards, rcd, islost


# Display the revealed cards
def cards_display(rcd):
    for i in range(0, len(rcd), 6):
        row_tp = rcd[i:i+6]
        row1 = "    ".join(f"{CARD_DICT[t[0]] if len(t) > 0 else ' '} {CARD_DICT[t[1]] if len(t) > 1 else ' '}".rstrip() for t in row_tp)
        row1 = "    " + row1
        print(row1.rstrip())

        row2 = "    ".join(f"{CARD_DICT[t[2]] if len(t) > 2 else ' '} {CARD_DICT[t[3]] if len(t) > 3 else ' '}".rstrip() for t in row_tp)
        row2 = "    " + row2
        print(row2.rstrip())

        if i + 6 < len(rcd):
            print()

if __name__ == "__main__":
    # deck create and shuffle
    revealed_cards, record = [], []
    deck = list(range(32))
    sd = input("Enter an integer to pass to the seed() function: ")
    seed(int(sd))
    shuffle(deck)

    # gameplay
    while True:
        if (not deck) and (not isLost):        # WIN
            print("So glad that you won! 😊\n")
            break
        elif isLost:        # LOST
            print("So sorry that you lost! ☹️\n")
            break
        else:
            revealed_cards, deck, record, isLost = play1turn(revealed_cards, deck, record, isLost)

    record = [x for x in record if x]
    cards_display(record)

# Part 2 Simulation
def simulate(n, i):
    # initialise
    global isLost
    total_rounds = 0     # total turns of each simulation
    left_rounds_log = defaultdict(list)
    runtime = 0
    for j in range(n):
        # shuffle each turn (per seed)
        deck_sim = list(range(32))
        cards_revealed, rcd = [], []
        seed(i+j)
        shuffle(deck_sim)
        # simulation gameplay
        while True:
            if (not deck_sim) or isLost:      # WIN or LOST
                rcd = [x for x in rcd if x]     # clean up the empty tuples
                break
            else:                       # continue the game session
                cards_revealed, deck_sim, rcd, isLost = play1turn(cards_revealed, deck_sim, rcd, isLost)
        this_rounds = len(rcd)
        left_rounds_log[len(deck_sim)].append(this_rounds)
        total_rounds += this_rounds
        isLost = False                  # reset game status

    # merge same values
    for x in left_rounds_log:
        left_rounds_log[x] = list(set(left_rounds_log[x]))
    log_sorted = {k: left_rounds_log[k] for k in sorted(left_rounds_log)}

    total_games = n
    # print
    h1, h2, h3 = "Number of cards left", "Number of rounds", "Frequency"
    w1, w2, w3 = len(h1), len(h2), len(h3)
    header = f"{h1} | {h2} | {h3}"
    print(header)
    print("-" * len(header))

    
    for cards_left, rounds_list in log_sorted.items():
        for j, rounds in enumerate(rounds_list):
            count = sum(1 for x in left_rounds_log[cards_left] if x == rounds)
            frequency = (count / total_games) * 100
            
            if j == 0:  # First line for this cards_left
                print(f"{cards_left:>20} | {rounds:<16} | {frequency:>9.2f}%")
            else:  # Additional lines for same cards_left
                print(f"{' ':>20} | {rounds:<16} | {frequency:>9.2f}%")
    
    return None