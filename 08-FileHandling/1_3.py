# Zadanie 1.3. Odczytujemy cały plik tekstowy w bloku with.
# Do przykładu używamy dostarczonego countries.txt.

from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.

file_path = Path(__file__).resolve().parent.parent / 'countries.txt'  # Wskazuje plik w folderze rozdziału.
with open(file_path, 'r', encoding='utf-8') as file:  # Otwiera plik do odczytu i zamknie go po wyjściu z bloku.
    content = file.read()  # Odczytuje całą zawartość jako jeden napis.

print(content, end='')  # Wypisuje treść, zachowując znaki końca wiersza z pliku.