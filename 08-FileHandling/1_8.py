# Zadanie 1.8. Wypisujemy tekst o zwierzętach i zliczamy jego słowa.

from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.

file_path = Path(__file__).resolve().parent.parent / 'pets.txt'  # Wskazuje dostarczony tekst o zwierzętach.
word_count = 0  # Ustawia początkową liczbę słów.
with open(file_path, 'r', encoding='utf-8') as file:  # Otwiera plik tekstowy do odczytu.
    for line in file:  # Pobiera kolejne wiersze tekstu.
        print(line, end='')  # Wyświetla wiersz, zachowując jego zapisany koniec linii.
        words = line.split()  # Dzieli wiersz na słowa oddzielone białymi znakami.
        word_count += len(words)  # Dodaje liczbę słów z tego wiersza do łącznego wyniku.

print(f'\nNumber of words: {word_count}')  # Przechodzi do nowej linii i wypisuje łączną liczbę słów.