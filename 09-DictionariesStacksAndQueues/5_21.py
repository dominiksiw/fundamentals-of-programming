# Zadanie 5.21. Zapisujemy przykładowy opis ulubionej książki w pliku favourite.json.

import json  # Udostępnia zapisywanie danych w formacie JSON.
from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.

book = {  # Tworzy słownik z pięcioma informacjami o książce.
    'title': 'The Hobbit',  # Zapisuje tytuł książki.
    'author': 'J.R.R. Tolkien',  # Zapisuje imię i nazwisko autora.
    'year': 1937,  # Zapisuje rok pierwszej publikacji jako liczbę całkowitą.
    'genre': 'Fantasy',  # Zapisuje gatunek książki.
    'favourite_detail': 'Przygoda Bilba i spotkanie ze smokiem.',  # Dodaje przykładowy powód wyboru książki.
}  # Kończy słownik opisujący książkę.

output_file = Path(__file__).resolve().with_name('favourite.json')  # Wskazuje plik wynikowy obok skryptu.
with output_file.open('w', encoding='utf-8') as file:  # Otwiera plik do zapisu w kodowaniu UTF-8.
    json.dump(book, file, ensure_ascii=False, indent=4)  # Zapisuje słownik z wcięciami i czytelnymi polskimi znakami.
    file.write('\n')  # Dodaje znak nowej linii na końcu pliku.
print('Data has been written to', output_file.name)  # Pokazuje nazwę zapisanego pliku.
