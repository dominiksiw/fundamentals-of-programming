# Zadanie 5.18. Pokazujemy informacje o psach młodszych niż pięć lat.

import json  # Wczytuje moduł do odczytu danych JSON.
from pathlib import Path  # Pozwala zbudować ścieżkę do pliku z danymi.

dogs_file = Path(__file__).resolve().parent.parent / 'dogs.json'  # Wskazuje plik z listą psów.
with dogs_file.open('r', encoding='utf-8') as file:  # Otwiera plik w trybie odczytu.
    dogs = json.load(file)  # Wczytuje listę słowników opisujących psy.

for dog in dogs:  # Sprawdza każdy rekord psa osobno.
    if dog['age'] < 5:  # Wybiera psy, których wiek jest mniejszy od pięciu.
        for key, value in dog.items():  # Pobiera nazwy i wartości wszystkich pól wybranego psa.
            print(f'{key}: {value}')  # Wypisuje informację o psie w osobnym wierszu.
        print()  # Dodaje odstęp przed następnym psem.
