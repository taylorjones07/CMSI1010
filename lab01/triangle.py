def print_triangle(character, lines):
    for count in range(1, lines + 1):
        print(character * count)


# Original 
print_triangle(character="@", lines=3)
print_triangle(character="&", lines=13)
print_triangle(character="o", lines=5)


# Challenge 3
def print_upside_down_triangle(character, lines):
    for count in range(lines, 0, -1):
        print(character * count)


print_upside_down_triangle(character="*", lines=5)