class ArrayBinaryTree:
    def __init__(self):
        self.tree = []

    def _ensure_size(self, index):
        if index >= len(self.tree):
            extension = [None] * (index - len(self.tree) + 1)
            self.tree.extend(extension)

    def set_root(self, value):
        self._ensure_size(0)
        self.tree[0] = value
        return 0

    def set_left(self, parent_index, value):
        if parent_index is None or parent_index >= len(self.tree) or self.tree[parent_index] is None:
            raise ValueError(f"Rodzic o indeksie {parent_index} nie istnieje.")
        child_index = 2 * parent_index + 1
        self._ensure_size(child_index)
        self.tree[child_index] = value
        return child_index

    def set_right(self, parent_index, value):
        if parent_index is None or parent_index >= len(self.tree) or self.tree[parent_index] is None:
            raise ValueError(f"Rodzic o indeksie {parent_index} nie istnieje.")
        child_index = 2 * parent_index + 2
        self._ensure_size(child_index)
        self.tree[child_index] = value
        return child_index

    def get_root(self):
        return 0 if len(self.tree) > 0 and self.tree[0] is not None else None

    def get_left(self, index):
        child_index = 2 * index + 1
        if child_index < len(self.tree) and self.tree[child_index] is not None:
            return child_index
        return None

    def get_right(self, index):
        child_index = 2 * index + 2
        if child_index < len(self.tree) and self.tree[child_index] is not None:
            return child_index
        return None

    def get_value(self, index):
        if index is not None and index < len(self.tree):
            return self.tree[index]
        return None

    def is_leaf(self, index):
        return self.get_left(index) is None and self.get_right(index) is None

    def draw(self, index=0, prefix="", is_left=True):
        if index is None or index >= len(self.tree) or self.tree[index] is None:
            return
        print(prefix + ("├── " if is_left else "└── ") + str(self.tree[index]))
        new_prefix = prefix + ("│   " if is_left else "    ")
        l_idx = 2 * index + 1
        r_idx = 2 * index + 2
        has_left = l_idx < len(self.tree) and self.tree[l_idx] is not None
        has_right = r_idx < len(self.tree) and self.tree[r_idx] is not None
        if has_left or has_right:
            self.draw(l_idx, new_prefix, True)
            self.draw(r_idx, new_prefix, False)


# Budowanie drzewa dla wyrażenia: (((5 + 2) * (2 - 1)) / ((2 + 9) + ((7 - 2) - 1)) * 8)

tree = ArrayBinaryTree()

# Główny operator: *
root = tree.set_root('*')

# Lewa część: (((5 + 2) * (2 - 1)) / ((2 + 9) + ((7 - 2) - 1)))
div = tree.set_left(root, '/')

# Lewa część dzielenia: ((5 + 2) * (2 - 1))
mult1 = tree.set_left(div, '*')

# (5 + 2)
add1 = tree.set_left(mult1, '+')
tree.set_left(add1, 5)
tree.set_right(add1, 2)

# (2 - 1)
sub1 = tree.set_right(mult1, '-')
tree.set_left(sub1, 2)
tree.set_right(sub1, 1)

# Prawa część dzielenia: ((2 + 9) + ((7 - 2) - 1))
add2 = tree.set_right(div, '+')

# (2 + 9)
add3 = tree.set_left(add2, '+')
tree.set_left(add3, 2)
tree.set_right(add3, 9)

# ((7 - 2) - 1)
sub2 = tree.set_right(add2, '-')

# (7 - 2)
sub3 = tree.set_left(sub2, '-')
tree.set_left(sub3, 7)
tree.set_right(sub3, 2)

# 1
tree.set_right(sub2, 1)

# Prawa część głównego mnożenia: 8
tree.set_right(root, 8)

# Wyświetlenie drzewa
print("Drzewo reprezentujące wyrażenie:")
print("(((5 + 2) * (2 - 1)) / ((2 + 9) + ((7 - 2) - 1))) * 8")
print()
tree.draw()