from cards import deal, poker_classification

while True:
    players = input("Enter the number of players(2-10): ")
    players = players.strip().lower()

    # Ends it
    if players == "bye" or players == "exit":
        break

    # Makes sure the user enters number
    try:
        players = int(players)
    except ValueError:
        print("Invalid number.")
        continue

    # Makes sure there are the correct players
    if players < 2 or players > 10:
        print("Enter a number between 2 and 10.")
        continue

    hands = deal(players, 5)

    # Prints the cards and hand
    for hand in hands:
        for card in hand:
            print(card, end=" ")

        print("is a " + poker_classification(hand))

    print()