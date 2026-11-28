# Zadanie 1.6. Sortujemy alfabetycznie wiersze z listą krajów.

from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.


def read_from_file(name):  # Definiuje funkcję, która przyjmuje nazwę lub ścieżkę pliku.
    with open(name, 'r', encoding='utf-8') as file:  # Otwiera wskazany plik do odczytu.
        content = file.read()  # Wczytuje cały plik jako jeden napis.
    return content  # Zwraca wczytany napis po zamknięciu pliku.


if __name__ == '__main__':  # Uruchamia przykład, gdy otwieramy ten plik jako program.
    file_path = Path(__file__).resolve().parent.parent / 'countries.txt'  # Wskazuje plik w folderze rozdziału.
    file_content = read_from_file(file_path)  # Wywołuje funkcję odczytującą treść.
    file_lines = file_content.splitlines()  # Dzieli treść na listę wierszy bez znaków końca linii.
    for line in sorted(file_lines):  # Pobiera wiersze w kolejności alfabetycznej.
        print(line)  # Wypisuje jeden rekord w osobnym wierszu.