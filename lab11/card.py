
from dataclasses import dataclass
from random import shuffle


@dataclass(frozen=True)
class Card:
    suit: str
    rank: int

    # Validates the suit and rank
    def __post_init__(self):
        if self.suit not in ("S", "H", "D", "C"):
            raise ValueError("suit must be one of 'S', 'H', 'D', 'C'")
        if self.rank not in range(1, 14):
            raise ValueError("rank must be an integer between 1 and 13")

    # Converts cards into readable strings
    def __str__(self):
        suit_str = {"S": "♠", "H": "♥", "D": "♦", "C": "♣"}[self.suit]
        rank_str = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(self.rank, str(self.rank))
        return f"{rank_str}{suit_str}"


# Creates a standard deck of 52 cards
def standard_deck():
    return [Card(suit, rank) for suit in "SHDC" for rank in range(1, 14)]


# Randomly shuffles the deck
def shuffled_deck():
    cards = standard_deck()
    shuffle(cards)
    return cards


# Deals one hand of five cards
def deal_one_five_card_hand():
    deck = shuffled_deck()
    return set(deck[:5])


# Challenge: Deals two hands of five cards
def deal_two_five_card_hands():
    return deal(2, 5)


# Challenge: Deals multiple hands
def deal(number_of_hands, cards_per_hand):
    if not isinstance(number_of_hands, int) or not isinstance(cards_per_hand, int):
        raise TypeError("Both parameters must be integers")

    if number_of_hands <= 0 or cards_per_hand <= 0:
        raise ValueError("Both parameters must be positive")

    if number_of_hands * cards_per_hand > 52:
        raise ValueError("Cannot deal more than 52 cards")

    deck = shuffled_deck()
    hands = [set() for _ in range(number_of_hands)]

    for _ in range(cards_per_hand):
        for hand in hands:
            hand.add(deck.pop())

    return hands
