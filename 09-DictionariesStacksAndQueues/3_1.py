# Zadanie 3.1. Dodajemy liczby na stos i sumujemy je w kolejności LIFO.
# LIFO oznacza, że element dodany jako ostatni zostaje zdjęty jako pierwszy.

from queue import LifoQueue  # Importuje klasę kolejki działającej jak stos.

numbers = LifoQueue()  # Tworzy pusty stos liczb.
for number in [2, 3, 7, 4, 1, 9, 8]:  # Pobiera liczby w kolejności wskazanej w poleceniu.
    numbers.put(number)  # Umieszcza bieżącą liczbę na szczycie stosu.

top = numbers.get()  # Zdejmuje ze szczytu ostatnio dodaną liczbę, czyli 8.
next_number = numbers.get()  # Zdejmuje ze szczytu kolejną liczbę, czyli 9.
print('Sum of the last two numbers:', top + next_number)  # Wypisuje sumę zdjętych liczb.

remaining_sum = 0  # Ustawia początkową sumę pozostałych liczb.
while not numbers.empty():  # Powtarza obliczenie, dopóki na stosie są liczby.
    remaining_sum += numbers.get()  # Zdejmuje szczyt stosu i dodaje zdjętą liczbę do sumy.
print('Sum of the remaining numbers:', remaining_sum)  # Wypisuje sumę 1, 4, 7, 3 i 2.
