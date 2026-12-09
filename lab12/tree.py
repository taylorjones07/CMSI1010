
from math import radians
from Tree.core import Tree
from PIL import Image

# Colors and appearance
background_color = (225, 240, 250)
leaf_color = (255, 150, 190)
trunk_width = 25
base_trunk_color = (80, 50, 30)
small_branch_color = (160, 110, 90)
branch_gradient = (*base_trunk_color, *small_branch_color)

# Tree structure
trunk_length = 200
first_branch_line = (0, 0, 0, -trunk_length)
scales_and_angles = [
    (0.75, radians(-30)),
    (0.70, radians(35)),
    (0.60, radians(5)),
]
age = 8

# Generate the tree
tree = Tree(pos=first_branch_line, branches=scales_and_angles)
tree.grow(age)
tree.move_in_rectangle()

# Create and display the image
image = Image.new("RGB", tree.get_size(), background_color)
tree.draw_on(image, branch_gradient, leaf_color, trunk_width)
image.show()
image.save("tree.png")
