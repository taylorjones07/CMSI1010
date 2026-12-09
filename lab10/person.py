
class Person:
    def __init__(self, name, born=None, died=None, mom=None, dad=None):
        self.name = name
        self.born = born
        self.died = died
        self.mom = mom
        self.dad = dad

    def life_span_text(self):
        return f"{self.born or '?'}-{self.died or '?'}"

    def __str__(self):
        span = f"({self.life_span_text()})"
        mom = self.mom.name if self.mom is not None else "?"
        dad = self.dad.name if self.dad is not None else "?"
        return f"{self.name} {span} mom: {mom}, dad: {dad}"

    # Check if two people are siblings
    def is_sibling_of(self, other):
        if other is None or self is other:
            return False

        same_mom = (
            self.mom is not None
            and other.mom is not None
            and self.mom is other.mom
        )

        same_dad = (
            self.dad is not None
            and other.dad is not None
            and self.dad is other.dad
        )

        return same_mom or same_dad

    def is_parent_of(self, other):
        return other is not None and (
            other.mom is self or other.dad is self
        )

    def is_child_of(self, other):
        return other is not None and other.is_parent_of(self)

    def is_grandparent_of(self, other):
        return other is not None and (
            (other.mom is not None
             and self.is_parent_of(other.mom))
            or
            (other.dad is not None
             and self.is_parent_of(other.dad))
        )

    # Return all known parents
    def parents(self):
        return [
            parent for parent in (self.mom, self.dad)
            if parent is not None
        ]

    # Challenge: Return all known grandparents
    def grandparents(self):
        result = []

        for parent in self.parents():
            for grandparent in parent.parents():
                if grandparent not in result:
                    result.append(grandparent)

        return result

    # Challenge: Return all known siblings
    def siblings(self, people):
        return [
            person for person in people
            if self.is_sibling_of(person)
        ]

    # Challenge: Determine whether two people are first cousins
    def is_first_cousin_of(self, other):
        if other is None or self is other:
            return False

        return any(
            parent.is_sibling_of(other_parent)
            for parent in self.parents()
            for other_parent in other.parents()
        )

    # Additional method: Return all known children
    def children(self, people):
        return [
            person for person in people
            if self.is_parent_of(person)
        ]

    # Additional method: Return all known ancestors
    def ancestors(self):
        result = set()

        for parent in self.parents():
            result.add(parent)
            result.update(parent.ancestors())

        return result

    # Recursively print the family tree
    def print_family_tree(self, prefix="", level=0):
        indent = "    " * level
        print(f"{prefix}{self.name} {self.life_span_text()}")

        if self.mom:
            self.mom.print_family_tree(
                f"  {indent}mom: ", level + 1
            )

        if self.dad:
            self.dad.print_family_tree(
                f"  {indent}dad: ", level + 1
            )
