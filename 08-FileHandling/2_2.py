# Zadanie 2.2. Zapisujemy siedem cudów świata w porządku alfabetycznym.

from pathlib import Path  # Wczytuje klasę do tworzenia ścieżek do plików.

seven_wonders = [  # Otwiera listę siedmiu nazw podanych w poleceniu.
    'Great Wall of China',  # Dodaje Wielki Mur Chiński.
    'Petra',  # Dodaje Petrę.
    'Christ the Redeemer',  # Dodaje posąg Chrystusa Odkupiciela.
    'Machu Picchu',  # Dodaje Machu Picchu.
    'Chichen Itza',  # Dodaje Chichen Itza.
    'Roman Colosseum',  # Dodaje Koloseum.
    'Taj Mahal',  # Dodaje Tadż Mahal.
]  # Zamyka listę cudów świata.

file_path = Path(__file__).resolve().with_name('seven_wonders.txt')  # Wskazuje plik wynikowy obok skryptu.
sorted_wonders = sorted(seven_wonders)  # Tworzy listę nazw w kolejności alfabetycznej.

with file_path.open('w', encoding='utf-8') as file:  # Otwiera plik do zapisu od początku i zamknie go po bloku.
    for wonder in sorted_wonders:  # Pobiera nazwy po kolei z posortowanej listy.
        file.write(wonder + '\n')  # Zapisuje bieżącą nazwę i kończy jej wiersz.
