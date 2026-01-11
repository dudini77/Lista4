import time
import matplotlib.pyplot as plt

# 1. Implementacja Stosu (Lista Jednokierunkowa)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stos:
    def __init__(self):
        self.head = None

    def push(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    def pop(self):
        if self.head:
            self.head = self.head.next

    def top(self):
        return self.head.data if self.head else None

# 2. Konfiguracja Eksperymentu
rozmiary = [10000, 20000, 50000, 100000, 200000, 400000]
czasy_push = []
czasy_pop = []
czasy_top = []

for n in rozmiary:
    stos = Stos()
    
    # A. Mierzymy PUSH (dodanie N elementów)
    start = time.time()
    for i in range(n):
        stos.push(i)
    czasy_push.append(time.time() - start)
    
    # B. Mierzymy TOP (wywołanie N razy)
    start = time.time()
    for i in range(n):
        _ = stos.top()
    czasy_top.append(time.time() - start)

    # C. Mierzymy POP (zdjęcie wszystkich N elementów)
    start = time.time()
    for i in range(n):
        stos.pop()
    czasy_pop.append(time.time() - start)

# 3. Generowanie Wykresów
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

# Wykres PUSH
ax1.plot(rozmiary, czasy_push, 'o-', color='blue')
ax1.set_title('Czas wykonania N operacji PUSH')
ax1.set_xlabel('Liczba elementów (N)')
ax1.set_ylabel('Czas (s)')
ax1.grid(True)

# Wykres TOP
ax2.plot(rozmiary, czasy_top, 'o-', color='green')
ax2.set_title('Czas wykonania N operacji TOP')
ax2.set_xlabel('Liczba operacji (N)')
ax2.grid(True)

# Wykres POP
ax3.plot(rozmiary, czasy_pop, 'o-', color='red')
ax3.set_title('Czas wykonania N operacji POP')
ax3.set_xlabel('Liczba elementów (N)')
ax3.grid(True)

plt.tight_layout()
plt.show()