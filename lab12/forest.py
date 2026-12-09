
from math import radians
from Tree.core import Tree
from PIL import Image

background_color = (220, 240, 250)

# Creates an individual tree
def create_tree(length, branches, age, leaf_color, width):
    tree = Tree(pos=(0, 0, 0, -length), branches=branches)
    tree.grow(age)
    tree.move_in_rectangle()

    image = Image.new("RGB", tree.get_size(), background_color)
    tree.draw_on(
        image,
        (80, 50, 30, 160, 110, 70),
        leaf_color,
        width
    )
    return image


# Different types of trees
pink_tree = create_tree(
    150,
    [(0.7, radians(-30)), (0.7, radians(30))],
    9,
    (255, 150, 190),
    20
)

green_tree = create_tree(
    200,
    [(0.75, radians(-25)), (0.7, radians(35))],
    10,
    (30, 160, 50),
    25
)

orange_tree = create_tree(
    170,
    [(0.65, radians(-40)), (0.7, radians(25))],
    9,
    (255, 150, 30),
    20
)

# Combine the trees into one image
trees = [pink_tree, green_tree, orange_tree]

width = sum(tree.width for tree in trees)
height = max(tree.height for tree in trees)

forest = Image.new("RGB", (width, height), background_color)

x = 0
for tree in trees:
    forest.paste(tree, (x, height - tree.height))
    x += tree.width

forest.show()
forest.save("forest.png")
