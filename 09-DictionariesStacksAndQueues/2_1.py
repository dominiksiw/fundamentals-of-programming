# Zadanie 2.1. Pokazujemy podstawowe operacje na zbiorach unikalnych elementów.
# Sortowanie służy wyłącznie do wyświetlenia elementów w stałej kolejności.

first = {1, 2, 3}  # Tworzy pierwszy zbiór liczb.
second = {3, 4}  # Tworzy drugi zbiór z jednym wspólnym elementem.
print('Intersection:', sorted(first & second))  # Wypisuje liczby występujące jednocześnie w obu zbiorach.
print('Union:', sorted(first | second))  # Wypisuje wszystkie liczby występujące w przynajmniej jednym zbiorze.
print('Difference:', sorted(first - second))  # Wypisuje liczby z pierwszego zbioru, których brakuje w drugim.
print('Symmetric difference:', sorted(first ^ second))  # Wypisuje liczby występujące dokładnie w jednym zbiorze.
print('Subset:', {1, 2}.issubset(first))  # Sprawdza, czy każda liczba ze zbioru {1, 2} występuje w pierwszym zbiorze.
