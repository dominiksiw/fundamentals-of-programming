# Zadanie 4.12. Rozdzielamy książki na cztery pliki według gatunku.

import csv  # Wczytuje moduł do odczytu i zapisu tabel CSV.
from pathlib import Path  # Wczytuje klasę do budowania ścieżek do plików.


def read_books(file_path):  # Definiuje funkcję odczytującą tabelę książek.
    with file_path.open("r", encoding="utf-8", newline="") as file:  # Otwiera wejściową tabelę CSV do odczytu.
        reader = csv.reader(file)  # Rozdziela pola kolejnych wierszy z uwzględnieniem zasad CSV.
        header = next(reader)  # Pobiera pierwszy wiersz z nazwami kolumn.
        books = list(reader)  # Zapisuje pozostałe wiersze na liście przed zamknięciem pliku.
    return header, books  # Zwraca nagłówek i listę książek.


def save_genre(header, books, genre, output_path):  # Definiuje funkcję zapisującą książki jednego gatunku.
    genre_index = header.index("Genre")  # Znajduje indeks kolumny z nazwą gatunku.
    with output_path.open("w", encoding="utf-8", newline="") as file:  # Otwiera plik docelowy, zastępując poprzednią zawartość.
        writer = csv.writer(file)  # Tworzy obiekt zapisujący dane w formacie CSV.
        writer.writerow(header)  # Zapisuje nagłówek, aby zachować nazwy kolumn.
        for book in books:  # Przegląda książki w kolejności z pliku wejściowego.
            if book[genre_index] == genre:  # Sprawdza, czy książka należy do wybranego gatunku.
                writer.writerow(book)  # Zapisuje wszystkie pola pasującej książki.


def main():  # Definiuje funkcję organizującą odczyt tabeli i zapis czterech plików.
    exercise_folder = Path(__file__).resolve().parent  # Wyznacza katalog zadania do zapisu wyników.
    input_path = exercise_folder.parent / "books.csv"  # Wskazuje tabelę książek w katalogu rozdziału.
    header, books = read_books(input_path)  # Wczytuje nagłówek i książki z tabeli.
    output_files = {  # Przypisuje nazwy plików do czterech gatunków z polecenia.
        "Fantasy": "books_fantasy.txt",  # Wskazuje plik na książki fantasy.
        "Historical": "books_historical.txt",  # Wskazuje plik na książki historyczne.
        "Romance": "books_romance.txt",  # Wskazuje plik na romanse.
        "Classic": "books_classic.txt",  # Wskazuje plik na klasykę.
    }  # Kończy słownik nazw plików.
    for genre, filename in output_files.items():  # Pobiera kolejno gatunek i odpowiadającą mu nazwę pliku.
        output_path = exercise_folder / filename  # Buduje ścieżkę do pliku wynikowego obok skryptu.
        save_genre(header, books, genre, output_path)  # Zapisuje dane książek wybranego gatunku.


if __name__ == "__main__":  # Sprawdza, czy ten plik został uruchomiony bezpośrednio.
    main()  # Uruchamia rozdzielanie książek na pliki.
