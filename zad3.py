class ArrayBinaryTree:
    def __init__(self):
        self.tree = []  # Inicjalizacja pustą listą

    def _ensure_size(self, index):
        """Metoda pomocnicza: rozszerza listę, jeśli indeks wykracza poza zakres."""
        if index >= len(self.tree):
            # Dodajemy tyle None, żeby indeks zmieścił się w tablicy
            extension = [None] * (index - len(self.tree) + 1)
            self.tree.extend(extension)

    # --- Seters (Ustawianie wartości) ---

    def set_root(self, value):
        """Ustawia korzeń pod indeksem 0."""
        self._ensure_size(0)
        self.tree[0] = value
        return 0  # Zwraca indeks korzenia

    def set_left(self, parent_index, value):
        """Tworzy lewe dziecko dla podanego indeksu rodzica."""
        if parent_index is None or parent_index >= len(self.tree) or self.tree[parent_index] is None:
            raise ValueError(f"Rodzic o indeksie {parent_index} nie istnieje.")
        
        child_index = 2 * parent_index + 1
        self._ensure_size(child_index)
        self.tree[child_index] = value
        return child_index

    def set_right(self, parent_index, value):
        """Tworzy prawe dziecko dla podanego indeksu rodzica."""
        if parent_index is None or parent_index >= len(self.tree) or self.tree[parent_index] is None:
            raise ValueError(f"Rodzic o indeksie {parent_index} nie istnieje.")
            
        child_index = 2 * parent_index + 2
        self._ensure_size(child_index)
        self.tree[child_index] = value
        return child_index

    # --- Get (Pobieranie indeksów i wartości) ---

    def get_root(self):
        """Zwraca indeks korzenia (0) jeśli istnieje."""
        return 0 if len(self.tree) > 0 and self.tree[0] is not None else None

    def get_left(self, index):
        """Zwraca INDEKS lewego dziecka."""
        child_index = 2 * index + 1
        if child_index < len(self.tree) and self.tree[child_index] is not None:
            return child_index
        return None

    def get_right(self, index):
        """Zwraca INDEKS prawego dziecka."""
        child_index = 2 * index + 2
        if child_index < len(self.tree) and self.tree[child_index] is not None:
            return child_index
        return None

    def get_parent(self, index):
        """Zwraca INDEKS rodzica."""
        if index == 0 or index is None:
            return None
        return (index - 1) // 2

    def get_sibling(self, index):
        """Zwraca INDEKS rodzeństwa (potrzebne np. do sprawdzania struktury)."""
        if index == 0 or index is None:
            return None
        
        # Jeśli jestem lewym (nieparzysty), brat to prawy (ja + 1)
        # Jeśli jestem prawym (parzysty), brat to lewy (ja - 1)
        sibling_index = index + 1 if index % 2 != 0 else index - 1

        if sibling_index < len(self.tree) and self.tree[sibling_index] is not None:
            return sibling_index
        return None

    def get_children(self, index):
        """Zwraca listę INDEKSÓW dzieci."""
        children = []
        l = self.get_left(index)
        r = self.get_right(index)
        if l is not None: children.append(l)
        if r is not None: children.append(r)
        return children

    

    def get_value(self, index):
        """Zwraca WARTOŚĆ węzła pod danym indeksem."""
        if index is not None and index < len(self.tree):
            return self.tree[index]
        return None

    def is_leaf(self, index):
        """Sprawdza czy węzeł jest liściem (ważne dla Zadania 5 - pochodna stałej/zmiennej)."""
        return self.get_left(index) is None and self.get_right(index) is None

    # --- Wizualizacja ---

    def draw(self, index=0, prefix="", is_left=True):
        """Rysuje drzewo w konsoli."""
        if index is None or index >= len(self.tree) or self.tree[index] is None:
            return

        print(prefix + ("├── " if is_left else "└── ") + str(self.tree[index]))
        
        new_prefix = prefix + ("│   " if is_left else "    ")
        
        # Obliczamy indeksy dzieci
        l_idx = 2 * index + 1
        r_idx = 2 * index + 2
        
        # Sprawdzamy istnienie dzieci przed rekurencją
        has_left = l_idx < len(self.tree) and self.tree[l_idx] is not None
        has_right = r_idx < len(self.tree) and self.tree[r_idx] is not None

        if has_left or has_right:
            self.draw(l_idx, new_prefix, True)
            self.draw(r_idx, new_prefix, False)
#rozwiazanie zad.3

def rozwiazanie_zadania_3():
    print("--- Rozwiązanie Zadania 3 ---")
    print("Rekonstrukcja drzewa na podstawie:")
    print("Preorder: EXAMFUN")
    print("Inorder:  MAFXUEN")
    
    abt = ArrayBinaryTree()

    # 1. Korzeń 'E'
    idx_e = abt.set_root('E')

    # 2. Dzieci E: Lewe 'X', Prawe 'N'
    idx_x = abt.set_left(idx_e, 'X')
    idx_n = abt.set_right(idx_e, 'N')

    # 3. Dzieci X: Lewe 'A', Prawe 'U'
    idx_a = abt.set_left(idx_x, 'A')
    idx_u = abt.set_right(idx_x, 'U')

    # 4. Dzieci A: Lewe 'M', Prawe 'F'
    idx_m = abt.set_left(idx_a, 'M')
    idx_f = abt.set_right(idx_a, 'F')

    # 'N' oraz 'U' są liśćmi w tej strukturze (nie mają dzieci), więc koniec.

    return abt

if __name__ == "__main__":
    drzewo_t = rozwiazanie_zadania_3()
    
    print("\nWygenerowane drzewo T:")
    drzewo_t.draw()
    
    print("\nReprezentacja tablicowa:")
    print(drzewo_t.tree)

    # Weryfikacja (ręczna analiza indeksów w tablicy):
    # Indeksy:
    # 0: E
    # 1: X (L dziecko E)
    # 2: N (P dziecko E)
    # 3: A (L dziecko X)
    # 4: U (P dziecko X)
    # 5: None (L dziecko N - brak)
    # 6: None (P dziecko N - brak)
    # 7: M (L dziecko A)
    # 8: F (P dziecko A)