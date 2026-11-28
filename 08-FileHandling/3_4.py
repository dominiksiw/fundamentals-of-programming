# Zadanie 3.4. Sumujemy kwoty wyrażone w euro w raporcie zakupów.

import re  # Udostępnia wyszukiwanie tekstu za pomocą wyrażeń regularnych.
from decimal import Decimal  # Udostępnia dokładne dodawanie kwot dziesiętnych.
from pathlib import Path  # Udostępnia wygodne tworzenie ścieżek do plików.

def total_spent(report):  # Przyjmuje tekst raportu zakupowego.
    pattern = r'€[ \t]*(\d+(?:[.,]\d{2})?)\b'  # Po znaku euro pobiera kwotę i ewentualne dwie cyfry centów.
    amounts = re.findall(pattern, report)  # Zbiera znalezione kwoty bez znaku euro.
    total = Decimal('0')  # Ustawia sumę początkową jako dokładne zero.
    for amount in amounts:  # Przechodzi kolejno po wszystkich znalezionych kwotach.
        total += Decimal(amount.replace(',', '.'))  # Zamienia ewentualny przecinek na kropkę i dolicza kwotę.
    return total  # Zwraca sumę wszystkich znalezionych kwot.


if __name__ == '__main__':  # Wczytuje raport i drukuje wynik przy bezpośrednim uruchomieniu.
    chapter_folder = Path(__file__).resolve().parent.parent  # Przechodzi z folderu zadania do folderu rozdziału.
    report_file = chapter_folder / 'report.txt'  # Składa ścieżkę do raportu.
    report = report_file.read_text(encoding='utf-8')  # Odczytuje raport z zachowaniem znaku euro.
    print(f'Total spent: €{total_spent(report):.2f}')  # Wyświetla końcową sumę z dwoma miejscami po kropce.
