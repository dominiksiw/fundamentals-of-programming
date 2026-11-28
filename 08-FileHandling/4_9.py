# Zadanie 4.9. Wypisujemy imiona, nazwiska i adresy e-mail grafików.
# Dokumentacja modułu csv znajduje się pod adresem https://docs.python.org/3/library/csv.html

import csv  # Wczytuje moduł do odczytu tabel CSV.
from pathlib import Path  # Wczytuje klasę do budowania ścieżek do plików.

chapter_folder = Path(__file__).resolve().parent.parent  # Wyznacza katalog rozdziału zawierający dane.
file_path = chapter_folder / "it_company.csv"  # Buduje ścieżkę do tabeli pracowników.

print("GRAPHIC DESIGNERS")  # Wypisuje tytuł zestawienia.
print("=================")  # Rysuje linię pod tytułem.

with file_path.open("r", encoding="utf-8", newline="") as file:  # Otwiera CSV w UTF-8 i przekazuje obsługę końców linii modułowi csv.
    employees = csv.DictReader(file)  # Czyta kolejne wiersze i udostępnia pola według nagłówków kolumn.
    for employee in employees:  # Pobiera dane jednego pracownika w każdym przebiegu pętli.
        if employee["Job Title"] == "Graphic Designer":  # Wybiera osoby zatrudnione na stanowisku grafika.
            first_name = employee["First Name"]  # Pobiera imię z odpowiedniej kolumny.
            last_name = employee["Last Name"]  # Pobiera nazwisko z odpowiedniej kolumny.
            email = employee["Email"]  # Pobiera adres e-mail z odpowiedniej kolumny.
            print(f"{first_name} {last_name},{email}")  # Wypisuje imię i nazwisko przed adresem e-mail.
