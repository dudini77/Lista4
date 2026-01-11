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


def derivative(tree, variable):
    """
    Oblicza pochodną wyrażenia.
    tree - drzewo ArrayBinaryTree z wyrażeniem
    variable - zmienna po której liczymy pochodną (np. 'x')
    """
    
    def copy_tree(src_tree, src_idx, dst_tree, dst_parent, left):
        """Kopiuje poddrzewo"""
        if src_idx is None:
            return
        val = src_tree.get_value(src_idx)
        new_idx = dst_tree.set_left(dst_parent, val) if left else dst_tree.set_right(dst_parent, val)
        l = src_tree.get_left(src_idx)
        r = src_tree.get_right(src_idx)
        if l is not None:
            copy_tree(src_tree, l, dst_tree, new_idx, True)
        if r is not None:
            copy_tree(src_tree, r, dst_tree, new_idx, False)
    
    def derive(tree, idx, var):
        """Liczy pochodną dla węzła"""
        if idx is None:
            return None
        
        val = tree.get_value(idx)
        left = tree.get_left(idx)
        right = tree.get_right(idx)
        
        # Stała -> 0
        if tree.is_leaf(idx) and val != var:
            result = ArrayBinaryTree()
            result.set_root(0)
            return result
        
        # Zmienna -> 1
        if tree.is_leaf(idx) and val == var:
            result = ArrayBinaryTree()
            result.set_root(1)
            return result
        
        # Dodawanie: (f+g)' = f' + g'
        if val == '+':
            result = ArrayBinaryTree()
            root = result.set_root('+')
            f_prim = derive(tree, left, var)
            g_prim = derive(tree, right, var)
            copy_tree(f_prim, 0, result, root, True)
            copy_tree(g_prim, 0, result, root, False)
            return result
        
        # Odejmowanie: (f-g)' = f' - g'
        if val == '-':
            result = ArrayBinaryTree()
            root = result.set_root('-')
            f_prim = derive(tree, left, var)
            g_prim = derive(tree, right, var)
            copy_tree(f_prim, 0, result, root, True)
            copy_tree(g_prim, 0, result, root, False)
            return result
        
        # Mnożenie: (f*g)' = f'*g + f*g'
        if val == '*':
            result = ArrayBinaryTree()
            root = result.set_root('+')
            # f'*g
            left_mult = result.set_left(root, '*')
            f_prim = derive(tree, left, var)
            copy_tree(f_prim, 0, result, left_mult, True)
            copy_tree(tree, right, result, left_mult, False)
            # f*g'
            right_mult = result.set_right(root, '*')
            copy_tree(tree, left, result, right_mult, True)
            g_prim = derive(tree, right, var)
            copy_tree(g_prim, 0, result, right_mult, False)
            return result
        
        # Dzielenie: (f/g)' = (f'*g - f*g')/g²
        if val == '/':
            result = ArrayBinaryTree()
            root = result.set_root('/')
            # Licznik
            num = result.set_left(root, '-')
            left_mult = result.set_left(num, '*')
            f_prim = derive(tree, left, var)
            copy_tree(f_prim, 0, result, left_mult, True)
            copy_tree(tree, right, result, left_mult, False)
            right_mult = result.set_right(num, '*')
            copy_tree(tree, left, result, right_mult, True)
            g_prim = derive(tree, right, var)
            copy_tree(g_prim, 0, result, right_mult, False)
            # Mianownik: g²
            denom = result.set_right(root, '^')
            copy_tree(tree, right, result, denom, True)
            result.set_right(denom, 2)
            return result
        
        # Potęga: (x^n)' = n*x^(n-1)*x'
        if val == '^':
            result = ArrayBinaryTree()
            n = tree.get_value(right)
            if n == 0:
                result.set_root(0)
                return result
            root = result.set_root('*')
            left_mult = result.set_left(root, '*')
            result.set_left(left_mult, n)
            power = result.set_right(left_mult, '^')
            copy_tree(tree, left, result, power, True)
            result.set_right(power, n - 1)
            base_prim = derive(tree, left, var)
            copy_tree(base_prim, 0, result, root, False)
            return result
        
        # Sin: (sin(f))' = cos(f)*f'
        if val == 'sin':
            result = ArrayBinaryTree()
            root = result.set_root('*')
            cos_node = result.set_left(root, 'cos')
            copy_tree(tree, left, result, cos_node, True)
            f_prim = derive(tree, left, var)
            copy_tree(f_prim, 0, result, root, False)
            return result
        
        # Cos: (cos(f))' = -sin(f)*f'
        if val == 'cos':
            result = ArrayBinaryTree()
            root = result.set_root('*')
            neg = result.set_left(root, '-')
            result.set_left(neg, 0)
            sin_node = result.set_right(neg, 'sin')
            copy_tree(tree, left, result, sin_node, True)
            f_prim = derive(tree, left, var)
            copy_tree(f_prim, 0, result, root, False)
            return result
        
        raise ValueError(f"Nieznany operator: {val}")
    
    return derive(tree, tree.get_root(), variable)


# PRZYKŁADY
if __name__ == "__main__":
    
    # Przykład 1: x³ + 2x
    print("PRZYKŁAD 1: x³ + 2x")
    tree1 = ArrayBinaryTree()
    root1 = tree1.set_root('+')
    pow_left = tree1.set_left(root1, '^')
    tree1.set_left(pow_left, 'x')
    tree1.set_right(pow_left, 3)
    mult_right = tree1.set_right(root1, '*')
    tree1.set_left(mult_right, 2)
    tree1.set_right(mult_right, 'x')
    
    print("\nWyrażenie:")
    tree1.draw()
    result1 = derivative(tree1, 'x')
    print("\nPochodna:")
    result1.draw()
    
    print("\n" + "="*50 + "\n")
    
    # Przykład 2: sin(2x) * x
    print("PRZYKŁAD 2: sin(2x) * x")
    tree2 = ArrayBinaryTree()
    root2 = tree2.set_root('*')
    sin_node = tree2.set_left(root2, 'sin')
    mult_2x = tree2.set_left(sin_node, '*')
    tree2.set_left(mult_2x, 2)
    tree2.set_right(mult_2x, 'x')
    tree2.set_right(root2, 'x')
    
    print("\nWyrażenie:")
    tree2.draw()
    result2 = derivative(tree2, 'x')
    print("\nPochodna:")
    result2.draw()
    
    print("\n" + "="*50 + "\n")
    
    # Przykład 3: (x+2) / x²
    print("PRZYKŁAD 3: (x+2) / x²")
    tree3 = ArrayBinaryTree()
    root3 = tree3.set_root('/')
    add_node = tree3.set_left(root3, '+')
    tree3.set_left(add_node, 'x')
    tree3.set_right(add_node, 2)
    pow_node = tree3.set_right(root3, '^')
    tree3.set_left(pow_node, 'x')
    tree3.set_right(pow_node, 2)
    
    print("\nWyrażenie:")
    tree3.draw()
    result3 = derivative(tree3, 'x')
    print("\nPochodna:")
    result3.draw()
    
    
 
