# Zadanie 2.3. Czytamy cały tekst z pliku i zapisujemy jego kopię.

from pathlib import Path  # Wczytuje klasę do tworzenia ścieżek do plików.

folder = Path(__file__).resolve().parent  # Ustala położenie folderu zadania.
original_file = folder.parent / 'healthy_lifestyle.txt'  # Wskazuje plik źródłowy w folderze części 08.
target_file = folder / 'copy_healthy_lifestyle.txt'  # Wskazuje plik wynikowy obok skryptu.

with original_file.open('r', encoding='utf-8', newline='') as file:  # Otwiera źródło do odczytu z zachowaniem końców linii.
    content = file.read()  # Wczytuje całą zawartość pliku jako jeden napis.

with target_file.open('w', encoding='utf-8', newline='') as file:  # Otwiera kopię do zapisu bez zmiany końców linii.
    file.write(content)  # Zapisuje odczytany tekst w pliku docelowym.
