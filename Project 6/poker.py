import random

SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
FACES = ['A'] + [str(number) for number in range(2, 11)] + ['J', 'Q', 'K']
NUM_FACES = 13
HAND_LENGTH = 5

def initialize_deck():
    """Create and return deck."""
    deck = []
    for suit in SUITS: 
        for face in FACES:
            deck.append((face, suit))
    return deck 
def face_counts(hand):
    """Return a list of counts of each distinct face in the hand."""
    faces = [card[0] for card in hand]
    uniq = []
    counts = []
    for f in faces:
        if f in uniq:
            idx = uniq.index(f)
            counts[idx] += 1
        else:
            uniq.append(f)
            counts.append(1)
    return counts
def is_full_house(hand):
    counts = face_counts(hand)
    return sorted(counts) == [2, 3]

def is_four_of_a_kind(hand):
    counts = face_counts(hand)
    return 4 in counts

def is_three_of_a_kind(hand):
    counts = face_counts(hand)
    return (3 in counts) and (2 not in counts)

def is_two_pairs(hand):
    counts = face_counts(hand)
    return counts.count(2) == 2

def is_pair(hand):
    counts = face_counts(hand)
    return counts.count(2) == 1


def check_hand(hand):
    print("\n***** Your hand is:", hand, "*****")
    print("Hand contains a full house:", is_full_house(hand))
    print("Hand contains four of a kind:", is_four_of_a_kind(hand))
    print("Hand contains three of a kind:", is_three_of_a_kind(hand))
    print("Hand contains two pairs:", is_two_pairs(hand))
    print("Hand contains a pair:", is_pair(hand))

if __name__ == '__main__':
    deck = initialize_deck()


    four_aces = deck[0::NUM_FACES] 
    four_of_a_kind = four_aces + [deck[1]]
    random.shuffle(four_of_a_kind)
    random_four_of_a_kind_tuple = tuple(four_of_a_kind)
    check_hand(random_four_of_a_kind_tuple)

    random.shuffle(deck)
    hand = tuple(deck[:HAND_LENGTH])
    check_hand(hand)