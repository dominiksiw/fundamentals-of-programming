# Zadanie 2.4. Zapisujemy dane pracowników na stanowisku Software Engineer.

import csv  # Wczytuje moduł do odczytu i zapisu danych rozdzielonych przecinkami.
from pathlib import Path  # Wczytuje klasę do tworzenia ścieżek do plików.

folder = Path(__file__).resolve().parent  # Ustala położenie folderu zadania.
employees_file = folder.parent / 'it_company.csv'  # Wskazuje plik z danymi pracowników w folderze części 08.
position_file = folder / 'software_engineer.txt'  # Wskazuje plik wynikowy obok skryptu.
job_title = 'Software Engineer'  # Ustala nazwę stanowiska, którego szukamy.

with employees_file.open('r', encoding='utf-8', newline='') as source:  # Otwiera plik CSV do odczytu i zachowuje znaki końca linii dla modułu csv.
    with position_file.open('w', encoding='utf-8', newline='') as target:  # Otwiera plik wynikowy do zapisu od początku.
        employees = csv.DictReader(source)  # Odczytuje nagłówki i przypisuje każdemu polu nazwę kolumny.
        writer = csv.writer(target)  # Przygotowuje zapis wierszy z polami rozdzielonymi przecinkami.
        for employee in employees:  # Pobiera kolejne rekordy pracowników.
            if employee['Job Title'] == job_title:  # Sprawdza dokładną nazwę stanowiska w odpowiedniej kolumnie.
                writer.writerow(employee.values())  # Zapisuje wszystkie pola pracownika w kolejności kolumn.
