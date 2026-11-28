# Zadanie 1.4. Wczytujemy wiersze z pliku za pomocą pętli for, jak w print_countries.py.

from pathlib import Path  # Importuje klasę, która ułatwia wskazanie położenia pliku.

file_path = Path(__file__).resolve().parent.parent / 'countries.txt'  # Wskazuje plik z krajami względem tego skryptu.
with open(file_path, 'r', encoding='utf-8') as file:  # Otwiera listę krajów do odczytu.
    for line in file:  # Pobiera jeden wiersz pliku w każdym obiegu pętli.
        print(line, end='')  # Wypisuje wiersz bez dodawania kolejnego znaku nowej linii przez print.