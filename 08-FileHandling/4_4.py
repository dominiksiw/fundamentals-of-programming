# Zadanie 4.4. Wyświetlamy plik CSV partiami po pięć wierszy.
# Nagłówek jest pierwszym z pięciu początkowych wierszy.

from pathlib import Path  # Udostępnia tworzenie ścieżek względem folderu skryptu.

chapter_folder = Path(__file__).resolve().parent.parent  # Wskazuje folder z danymi rozdziału.
csv_file = chapter_folder / 'it_company.csv'  # Wybiera plik z danymi pracowników.

with csv_file.open(encoding='utf-8') as file:  # Otwiera plik tekstowy i zamyka go po wyjściu z bloku.
    for line_number, line in enumerate(file, start=1):  # Odczytuje każdy wiersz wraz z numerem liczonym od 1.
        print(line.rstrip('\n'))  # Usuwa końcową nową linię, którą print od razu dodaje z powrotem.
        if line_number % 5 == 0:  # Sprawdza, czy właśnie wyświetlono pełną partię pięciu wierszy.
            input('Press Enter key...\n')  # Zatrzymuje wypisywanie do czasu naciśnięcia Enter.
