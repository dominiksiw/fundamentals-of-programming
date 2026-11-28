# Zadanie 4.10. Wybieramy ubrania o cenie poniżej 60 i zapasie poniżej 40 sztuk.

import csv  # Wczytuje moduł do odczytu tabel CSV.
from pathlib import Path  # Wczytuje klasę do budowania ścieżek do plików.

chapter_folder = Path(__file__).resolve().parent.parent  # Wyznacza katalog rozdziału zawierający dane.
file_path = chapter_folder / "clothing.csv"  # Buduje ścieżkę do tabeli ubrań.

with file_path.open("r", encoding="utf-8", newline="") as file:  # Otwiera tabelę i przekazuje obsługę końców linii modułowi csv.
    products = csv.DictReader(file)  # Udostępnia każdy produkt jako słownik z nazwami kolumn.
    for product in products:  # Pobiera po jednym produkcie z tabeli.
        price = float(product["Price"])  # Zamienia tekst z kolumny Price na liczbę dziesiętną.
        stock = int(product["Stock_Quantity"])  # Zamienia liczbę sztuk na liczbę całkowitą.
        if price < 60 and stock < 40:  # Sprawdza, czy oba ograniczenia są jednocześnie spełnione.
            name = product["Product_Name"]  # Odczytuje nazwę produktu.
            size = product["Size"]  # Odczytuje rozmiar, aby rozróżniać warianty produktu.
            color = product["Color"]  # Odczytuje kolor, aby rozróżniać warianty produktu.
            print(f"{name} ({size}, {color}) - price: {price:.2f}, stock: {stock}")  # Wypisuje wariant, cenę i liczbę sztuk.
