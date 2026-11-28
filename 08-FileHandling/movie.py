# Zadanie 2.1. Zapisujemy tytuł filmu, nazwisko reżysera i nazwisko głównego aktora.

from pathlib import Path  # Wczytuje klasę do tworzenia ścieżek do plików.


def main():  # Łączy przygotowanie danych filmu i ich zapis do pliku.
    movie_title = 'Inception'  # Przechowuje tytuł filmu.
    director = 'Christopher Nolan'  # Przechowuje imię i nazwisko reżysera.
    lead_actor = 'Leonardo DiCaprio'  # Przechowuje imię i nazwisko aktora w głównej roli.
    file_name = 'movie_details.txt'  # Ustala nazwę pliku wynikowego.
    path = Path(__file__).resolve().with_name(file_name)  # Tworzy ścieżkę do pliku obok tego skryptu.

    with path.open('w', encoding='utf-8') as file:  # Otwiera plik do zapisu od początku i zamknie go po bloku.
        file.write(f'Movie Title: {movie_title}\n')  # Zapisuje tytuł filmu i znak końca linii.
        file.write(f'Director: {director}\n')  # Zapisuje dane reżysera w następnym wierszu.
        file.write(f'Lead Actor: {lead_actor}\n')  # Zapisuje dane aktora i kończy ostatni wiersz.

    print(f'Movie details have been written to {file_name}.')  # Potwierdza zapis i podaje nazwę pliku.


if __name__ == '__main__':  # Wykonuje poniższy kod po bezpośrednim uruchomieniu pliku movie.py.
    main()  # Tworzy plik z danymi filmu.
