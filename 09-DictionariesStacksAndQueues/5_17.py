# Zadanie 5.17. Wypisujemy informacje o miastach zapisanych w tablicy JSON.

import json  # Wczytuje funkcję odczytującą dane JSON.
from pathlib import Path  # Udostępnia tworzenie ścieżek względem położenia skryptu.

cities_file = Path(__file__).resolve().parent.parent / 'cities.json'  # Wskazuje plik miast w folderze rozdziału.
with cities_file.open('r', encoding='utf-8') as file:  # Otwiera plik w kodowaniu obsługującym polskie znaki.
    cities = json.load(file)  # Odczytuje listę, której elementami są słowniki z danymi miast.

for city in cities:  # Wybiera jeden słownik z danymi miasta.
    for key, value in city.items():  # Przechodzi po wszystkich polach tego miasta.
        print(f'{key}: {value}')  # Wypisuje nazwę pola oraz jego wartość.
    print()  # Oddziela dane kolejnych miast pustym wierszem.
