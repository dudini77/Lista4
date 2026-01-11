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

    # --- Getters (Pobieranie indeksów i wartości) ---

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

    # --- Metody pomocnicze (Kluczowe dla Zadania 3 i 5) ---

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


#przykladowe uzycie 
if __name__ == "__main__":
    # 1. Inicjalizacja
    abt = ArrayBinaryTree()
    print("--- Budowanie drzewa dla wyrażenia: (5 + 2) * (2 - 1) ---")

    # KROK 1: Ustawiamy korzeń (główne mnożenie)
    # Zapisujemy indeks (0), żeby móc dodawać do niego dzieci
    root_idx = abt.set_root('*') 

    # KROK 2: Budujemy lewą stronę (5 + 2)
    # Dodajemy operator '+' jako lewe dziecko korzenia i łapiemy jego indeks
    idx_plus = abt.set_left(root_idx, '+')
    
    # Do tego plusa dodajemy liczby (liście)
    abt.set_left(idx_plus, 5)
    abt.set_right(idx_plus, 2)

    # KROK 3: Budujemy prawą stronę (2 - 1)
    # Dodajemy operator '-' jako prawe dziecko korzenia i łapiemy jego indeks
    idx_minus = abt.set_right(root_idx, '-')
    
    # Do tego minusa dodajemy liczby
    abt.set_left(idx_minus, 2)
    abt.set_right(idx_minus, 1)

    # 2. Wyświetlanie (Zadanie 2/Zadanie 5 - wizualizacja)
    print("\n--- Wizualizacja drzewa ---")
    abt.draw()

    # 3. Testowanie metod pomocniczych (potrzebne do Zadania 5 - pochodne)
    print("\n--- Analiza węzłów ---")
    
    # Sprawdźmy korzeń
    print(f"Korzeń (indeks {root_idx}): '{abt.get_value(root_idx)}'")
    print(f"Czy korzeń jest liściem? {abt.is_leaf(root_idx)}") 
    
    # Sprawdźmy lewe dziecko plusa (czyli liczbę 5)
    # Najpierw pobieramy indeks lewego dziecka węzła 'plus'
    idx_leaf_5 = abt.get_left(idx_plus)
    val_leaf_5 = abt.get_value(idx_leaf_5)
    
    print(f"Węzeł pod plusem (indeks {idx_leaf_5}): '{val_leaf_5}'")
    print(f"Czy to jest liść? {abt.is_leaf(idx_leaf_5)}")

    # 4. Testowanie nawigacji "w górę" i "w bok"
    print("\n--- Nawigacja ---")
    # Jaki jest rodzic węzła '-' ? Powinien być '*'
    parent_of_minus = abt.get_parent(idx_minus)
    print(f"Rodzic węzła '-' to indeks: {parent_of_minus} (Wartość: '{abt.get_value(parent_of_minus)}')")

    # Jaki jest brat węzła '+' ? Powinien być '-'
    sibling_of_plus = abt.get_sibling(idx_plus)
    print(f"Brat węzła '+' to indeks: {sibling_of_plus} (Wartość: '{abt.get_value(sibling_of_plus)}')")
    
    # 5. Podgląd tablicy
    print("\n--- Reprezentacja wewnętrzna (tablica) ---")
    print(abt.tree)