# Zadanie 1.9. Wybieramy z pliku CSV pracowników na stanowisku Software Engineer.

import csv  # Importuje moduł do odczytu plików CSV.
from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.

file_path = Path(__file__).resolve().parent.parent / 'it_company.csv'  # Wskazuje plik CSV w folderze rozdziału.
job_title = 'Software Engineer'  # Ustawia nazwę szukanego stanowiska.
number = 1  # Ustawia numer pierwszego pasującego pracownika.
with open(file_path, 'r', encoding='utf-8', newline='') as file:  # Otwiera plik, zostawiając obsługę końców wierszy modułowi csv.
    employees = csv.DictReader(file)  # Czyta wiersze jako słowniki, których kluczami są nagłówki kolumn.
    for employee in employees:  # Sprawdza po kolei rekordy pracowników.
        if employee['Job Title'] == job_title:  # Wybiera pracownika o dokładnie takim stanowisku.
            name = f"{employee['First Name']} {employee['Last Name']}"  # Łączy imię i nazwisko.
            email = employee['Email']  # Odczytuje adres e-mail z odpowiedniej kolumny.
            print(f'{number}. {name}, {job_title}, {email}')  # Wypisuje numer i dane wybranego pracownika.
            number += 1  # Zwiększa numer po wypisaniu pasującej pozycji.