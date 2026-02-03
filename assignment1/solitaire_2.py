from itertools import chain
from random import seed, shuffle
from collections import defaultdict
import unicodedata, sys

# INSERT YOUR CODE HERE

CARD_DICT = {
    # Hearts
    0: unicodedata.lookup("PLAYING CARD ACE OF HEARTS"),
    1: unicodedata.lookup("PLAYING CARD TWO OF HEARTS"),
    2: unicodedata.lookup("PLAYING CARD THREE OF HEARTS"),
    3: unicodedata.lookup("PLAYING CARD FOUR OF HEARTS"),
    4: unicodedata.lookup("PLAYING CARD FIVE OF HEARTS"),
    5: unicodedata.lookup("PLAYING CARD SIX OF HEARTS"),
    6: unicodedata.lookup("PLAYING CARD SEVEN OF HEARTS"),
    7: unicodedata.lookup("PLAYING CARD EIGHT OF HEARTS"),
    8: unicodedata.lookup("PLAYING CARD NINE OF HEARTS"),
    9: unicodedata.lookup("PLAYING CARD TEN OF HEARTS"),
    10: unicodedata.lookup("PLAYING CARD JACK OF HEARTS"),
    11: unicodedata.lookup("PLAYING CARD QUEEN OF HEARTS"),
    12: unicodedata.lookup("PLAYING CARD KING OF HEARTS"),
    # Diamonds
    13: unicodedata.lookup("PLAYING CARD ACE OF DIAMONDS"),
    14: unicodedata.lookup("PLAYING CARD TWO OF DIAMONDS"),
    15: unicodedata.lookup("PLAYING CARD THREE OF DIAMONDS"),
    16: unicodedata.lookup("PLAYING CARD FOUR OF DIAMONDS"),
    17: unicodedata.lookup("PLAYING CARD FIVE OF DIAMONDS"),
    18: unicodedata.lookup("PLAYING CARD SIX OF DIAMONDS"),
    19: unicodedata.lookup("PLAYING CARD SEVEN OF DIAMONDS"),
    20: unicodedata.lookup("PLAYING CARD EIGHT OF DIAMONDS"),
    21: unicodedata.lookup("PLAYING CARD NINE OF DIAMONDS"),
    22: unicodedata.lookup("PLAYING CARD TEN OF DIAMONDS"),
    23: unicodedata.lookup("PLAYING CARD JACK OF DIAMONDS"),
    24: unicodedata.lookup("PLAYING CARD QUEEN OF DIAMONDS"),
    25: unicodedata.lookup("PLAYING CARD KING OF DIAMONDS"),
    # Clubs
    26: unicodedata.lookup("PLAYING CARD ACE OF CLUBS"),
    27: unicodedata.lookup("PLAYING CARD TWO OF CLUBS"),
    28: unicodedata.lookup("PLAYING CARD THREE OF CLUBS"),
    29: unicodedata.lookup("PLAYING CARD FOUR OF CLUBS"),
    30: unicodedata.lookup("PLAYING CARD FIVE OF CLUBS"),
    31: unicodedata.lookup("PLAYING CARD SIX OF CLUBS"),
    32: unicodedata.lookup("PLAYING CARD SEVEN OF CLUBS"),
    33: unicodedata.lookup("PLAYING CARD EIGHT OF CLUBS"),
    34: unicodedata.lookup("PLAYING CARD NINE OF CLUBS"),
    35: unicodedata.lookup("PLAYING CARD TEN OF CLUBS"),
    36: unicodedata.lookup("PLAYING CARD JACK OF CLUBS"),
    37: unicodedata.lookup("PLAYING CARD QUEEN OF CLUBS"),
    38: unicodedata.lookup("PLAYING CARD KING OF CLUBS"),
    # Spades
    39: unicodedata.lookup("PLAYING CARD ACE OF SPADES"),
    40: unicodedata.lookup("PLAYING CARD TWO OF SPADES"),
    41: unicodedata.lookup("PLAYING CARD THREE OF SPADES"),
    42: unicodedata.lookup("PLAYING CARD FOUR OF SPADES"),
    43: unicodedata.lookup("PLAYING CARD FIVE OF SPADES"),
    44: unicodedata.lookup("PLAYING CARD SIX OF SPADES"),
    45: unicodedata.lookup("PLAYING CARD SEVEN OF SPADES"),
    46: unicodedata.lookup("PLAYING CARD EIGHT OF SPADES"),
    47: unicodedata.lookup("PLAYING CARD NINE OF SPADES"),
    48: unicodedata.lookup("PLAYING CARD TEN OF SPADES"),
    49: unicodedata.lookup("PLAYING CARD JACK OF SPADES"),
    50: unicodedata.lookup("PLAYING CARD QUEEN OF SPADES"),
    51: unicodedata.lookup("PLAYING CARD KING OF SPADES")
}

# functions helping get info of card
def get_suit(card_index):
    # 'Hearts' = 0, 'Diamonds' = 1, 'Clubs' = 2, 'Spades' = 3
    return card_index // 13

def get_rank(card_index):
    # 0 for Ace, 1 for Two, ..., 10 for Jack, 11 for Queen, 12 for King
    return card_index % 13

def is_black(card_index):
    suit_index = get_suit(card_index)
    return suit_index == 2 or suit_index == 3


OUTPUT_LINES = []       # store all output

# remove the following spaces
def store_output(line=''):
    OUTPUT_LINES.append(line.rstrip())

def get_card_symbol(card_index):
    return CARD_DICT.get(card_index, "??")

def format_stack(stack):
    return '[' * len(stack)

def format_discard(discard_pile):
    if not discard_pile:
        return ""
    top_card_symbol = get_card_symbol(discard_pile[-1])
    return '[' * (len(discard_pile) - 1) + top_card_symbol

def format_table(columns, rows):
    output = []
    column_indent = ["", "\t", "\t\t", "\t\t\t"]
    for i in range(4):
        line = column_indent[i] + ' '.join(get_card_symbol(c) for c in columns[i])
        output.append(line.rstrip())

    row_indent = "\t" * 5
    for i in range(4):
        line = row_indent + ' '.join(get_card_symbol(r) for r in rows[i])
        output.append(line.rstrip())

    return output

def print_and_store_message(message, stack, discard, columns, rows, show_table=False):
    store_output("")
    store_output(message)

    store_output(format_stack(stack))
    store_output(format_discard(discard))

    if show_table:
        table_output = format_table(columns, rows)
        for line in table_output:
            store_output(line)


def can_extend_row(card, row):
    rank = get_rank(card)
    is_card_black = is_black(card)

    if not row:
        return rank == 1

    last_card = row[-1]
    last_rank = get_rank(last_card)
    is_last_black = is_black(last_card)

    if is_card_black == is_last_black:
        return False

    try:
        current_pos = EXPECTED_ROW_RANKS.index(last_rank)
        expected_rank = EXPECTED_ROW_RANKS[current_pos + 1]
    except (ValueError, IndexError):
        return False

    return rank == expected_rank


EXPECTED_COL_RANKS = [0, 2, 4, 6, 8, 10, 12]
EXPECTED_ROW_RANKS = [1, 3, 5, 7, 9, 11]


def can_extend_column(card, column):
    rank = get_rank(card)
    is_card_black = is_black(card)

    if not column:
        return rank == 0

    last_card = column[-1]
    last_rank = get_rank(last_card)
    is_last_black = is_black(last_card)

    if is_card_black == is_last_black:
        return False

    try:
        current_pos = EXPECTED_COL_RANKS.index(last_rank)
        expected_rank = EXPECTED_COL_RANKS[current_pos + 1]
    except (ValueError, IndexError):
        return False

    return rank == expected_rank


def can_extend_row(card, row):
    rank = get_rank(card)
    is_card_black = is_black(card)

    if not row:
        return rank == 1

    last_card = row[-1]
    last_rank = get_rank(last_card)
    is_last_black = is_black(last_card)

    if is_card_black == is_last_black:
        return False

    try:
        current_pos = EXPECTED_ROW_RANKS.index(last_rank)
        expected_rank = EXPECTED_ROW_RANKS[current_pos + 1]
    except (ValueError, IndexError):
        return rank == expected_rank


def attempt_placement(card, columns, rows, source_is_stack):
    rank = get_rank(card)
    placed = False
    message = None
    show_table = False

    if not source_is_stack and (rank == 0 or rank == 1):
        pass
    elif rank == 0:  # Ace
        for i in range(4):
            if not columns[i]:
                columns[i].append(card)
                placed = True
                message = "Starting a column 🙂"
                show_table = True
                break
    elif rank == 1:  # Two
        for i in range(4):
            if not rows[i]:
                rows[i].append(card)
                placed = True
                message = "Starting a row 🙂"
                show_table = True
                break

    if not placed:
        extendable_columns = [i for i in range(4) if can_extend_column(card, columns[i])]
        extendable_rows = [i for i in range(4) if can_extend_row(card, rows[i])]

        if extendable_columns:
            i = extendable_columns[0]
            columns[i].append(card)
            placed = True

            source_desc = "card drawn from the stack" if source_is_stack else "top card of the discard pile"
            message = f"Extending a column by using the {source_desc} 🙂"
            show_table = True

        elif extendable_rows:
            i = extendable_rows[0]
            rows[i].append(card)
            placed = True

            source_desc = "card drawn from the stack" if source_is_stack else "top card of the discard pile"
            message = f"Extending a row by using the {source_desc} 🙂"
            show_table = True

    if not placed:
        if source_is_stack:
            message = "Cannot use the card drawn from the stack 🙂"
            show_table = False
        else:
            message = "Cannot use the top card of the discard pile 🙂"
            show_table = False

    return placed, message, show_table


def play_round(current_stack, columns, rows, round_num):

    discard_pile = []

    if round_num == 2 or round_num == 3:
        store_output("")
        store_output("")

    round_names = {1: "first", 2: "second", 3: "third"}
    store_output(f"Starting {round_names[round_num]} round...")

    while current_stack:
        drawn_card = current_stack.pop(0)

        placed_from_stack, message_stack, show_table_stack = attempt_placement(
            drawn_card, columns, rows, source_is_stack=True
        )

        print_and_store_message(message_stack, current_stack, discard_pile, columns, rows, show_table=show_table_stack)

        if not placed_from_stack:
            discard_pile.append(drawn_card)

        while discard_pile:
            top_discard = discard_pile[-1]

            placed_from_discard, message_discard, show_table_discard = attempt_placement(
                top_discard, columns, rows, source_is_stack=False
            )

            print_and_store_message(message_discard, current_stack, discard_pile, columns, rows,
                                    show_table=show_table_discard)

            if placed_from_discard:
                discard_pile.pop()
            else:
                break


    all_placed = all(len(c) == 7 for c in columns) and all(len(r) == 6 for r in rows)

    store_output("")

    if all_placed:
        store_output("All cards have been placed on the table, the game is won.")
        return True, []

    if discard_pile:
        if round_num < 3:
            return False, discard_pile
        else:
            store_output("If any cards remain and this was the third round, the game is lost.")
            return True, []

    return True, []

def run_game(initial_deck):

    current_stack = initial_deck
    columns = [[] for _ in range(4)]
    rows = [[] for _ in range(4)]

    game_over = False
    round_num = 1

    while not game_over and round_num <= 3:
        game_over, next_stack = play_round(current_stack, columns, rows, round_num)
        current_stack = next_stack
        round_num += 1

# main runtime
def process_command(command, total_lines):

    if command == 'q':
        sys.exit(0)

    try:
        if '--' in command:
            parts = command.split('--')
            m = int(parts[0])
            n = int(parts[1])

            if not (1 <= m <= n <= total_lines):
                return

            for line in OUTPUT_LINES[m - 1:n]:
                print(line)
            return

        num = int(command)

        if num > 0:
            if not (1 <= num <= total_lines):
                return
            for line in OUTPUT_LINES[:num]:
                print(line)
        elif num < 0:
            n = -num
            if not (1 <= n <= total_lines):
                return
            for line in OUTPUT_LINES[total_lines - n:]:
                print(line)
        else:
            return

    except ValueError:
        # Non integer or wrong interval format
        return
    except IndexError:
        return


if __name__ == '__main__':
    # deck create and shuffle
    deck = list(range(52))
    try:
        sd = input("Enter an integer to pass to the seed() function: ")
        seed(int(sd))
    except ValueError:
        sys.exit(1)
    shuffle(deck)

    run_game(deck)

    total_lines = len(OUTPUT_LINES)

    for line in OUTPUT_LINES:
        print(line)

    while True:
        print(f"\nThere are {total_lines} lines of output; what do you want me to do?\n")
        print(f"Enter: q to quit")
        print(f"       a last line number (between 1 and {total_lines})")
        print(f"       a first line number (between -1 and -{total_lines})")
        print(f"       a range of line numbers (of the form m--n with 1 <= m <= n <= {total_lines})       ")

        try:
            sys.stdout.write("       ")
            sys.stdout.flush()
            command = sys.stdin.readline().rstrip('\n')
            if not command:
                continue

            command_stripped = command.strip()
            process_command(command_stripped, total_lines)

        except EOFError:
            break
        except Exception:
            continue