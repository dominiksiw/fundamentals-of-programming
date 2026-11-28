# Zadanie 1.5. Wypisujemy listę krajów z numerami od 1.

from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.


def main():  # Definiuje funkcję drukującą ponumerowaną listę krajów.
    file_path = Path(__file__).resolve().parent.parent / 'countries.txt'  # Szuka pliku w folderze rozdziału.
    with open(file_path, 'r', encoding='utf-8') as file:  # Otwiera listę krajów do odczytu.
        for number, line in enumerate(file, start=1):  # Do każdego wiersza dobiera kolejny numer od 1.
            print(f'{number}. {line}', end='')  # Wypisuje numer i zachowuje znak nowej linii z pliku.


if __name__ == '__main__':  # Pozwala uruchomić plik również bezpośrednio.
    main()  # Drukuje ponumerowaną listę.
