# Zadanie 5.16. Odczytujemy i wypisujemy informacje o komputerze z pliku JSON.

import json  # Wczytuje funkcję json.load do odczytu pliku JSON.
from pathlib import Path  # Udostępnia budowanie ścieżek niezależnie od katalogu terminala.

computer_file = Path(__file__).resolve().parent.parent / 'computer.json'  # Wskazuje dane w folderze rozdziału.
with computer_file.open('r', encoding='utf-8') as file:  # Otwiera plik do odczytu i automatycznie go zamyka.
    computer = json.load(file)  # Zamienia obiekt JSON na słownik Pythona.

for key, value in computer.items():  # Odczytuje kolejno pary nazwa pola i wartość.
    print(f'{key}: {value}')  # Wypisuje jedną informację o komputerze na wiersz.
