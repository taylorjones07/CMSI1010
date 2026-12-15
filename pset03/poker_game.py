
from cards import deal, poker_classification

MIN_PLAYERS = 2
MAX_PLAYERS = 10
CARDS_PER_HAND = 5

while True:
    answer = input(
        f"Enter the number of players ({MIN_PLAYERS}-{MAX_PLAYERS}): "
    ).strip().lower()

    if answer in ("bye", "exit"):
        break

    try:
        players = int(answer)
    except ValueError:
        print("Please enter a whole number.")
        continue

    if not MIN_PLAYERS <= players <= MAX_PLAYERS:
        print(f"Enter a number between {MIN_PLAYERS} and {MAX_PLAYERS}.")
        continue

    hands = deal(players, CARDS_PER_HAND)

    for hand in hands:
        print(
            " ".join(str(card) for card in hand),
            "is a",
            poker_classification(hand),
        )

    print()
