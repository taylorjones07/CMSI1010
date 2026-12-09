
import sys

move_count = 0
rods = {}


# Recursively move disks between rods
def move(n, source, destination, auxiliary):
    global move_count

    if n > 0:
        move(n - 1, source, auxiliary, destination)

        move_count += 1

        print(f"Move {move_count}: Move disk {n} from {source} to {destination}")

        # Update the rods after each move
        disk = rods[source].pop()
        rods[destination].append(disk)

        print(f"A: {rods['A']}")
        print(f"B: {rods['B']}")
        print(f"C: {rods['C']}")
        print()

        move(n - 1, auxiliary, destination, source)


# Calculate the minimum number of moves
def minimum_moves(n):
    return 2 ** n - 1


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Exactly one argument is required")

        if not sys.argv[1].isdigit():
            raise ValueError("The argument must be a positive integer")

        number_of_disks = int(sys.argv[1])

        if number_of_disks < 1 or number_of_disks > 20:
            raise ValueError(
                "The argument must be between 1 and 20, inclusive"
            )

        # Set up the starting positions of the disks
        rods = {
            "A": list(range(number_of_disks, 0, -1)),
            "B": [],
            "C": []
        }

        print("Starting positions:")
        print(f"A: {rods['A']}")
        print(f"B: {rods['B']}")
        print(f"C: {rods['C']}")
        print()

        move(number_of_disks, "A", "B", "C")

        print(f"Total moves: {move_count}")
        print(f"Minimum moves required: {minimum_moves(number_of_disks)}")

    except ValueError as e:
        print(f"Error: {e}")
