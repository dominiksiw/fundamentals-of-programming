# Zadanie 5.23. Wypisujemy 10 kursów kupna i sprzedaży EUR z tabeli C NBP.
# Dane JSON: https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json
# Odpowiedź NBP jest zapisana jako euro.json w tym samym folderze co skrypt.

import json  # Udostępnia odczyt zapisanej odpowiedzi JSON.
from pathlib import Path  # Udostępnia budowanie ścieżki do pliku z kursami.

rates_file = Path(__file__).resolve().with_name('euro.json')  # Wskazuje zapisane kursy obok programu.
with rates_file.open('r', encoding='utf-8') as file:  # Otwiera plik z danymi NBP.
    data = json.load(file)  # Odczytuje odpowiedź jako słownik z listą notowań.

print(f'{"Date":<16}{"Buying Rate":<16}{"Selling Rate"}')  # Ustawia nagłówki w kolumnach z odstępami.
print('=' * 44)  # Wypisuje linię oddzielającą nagłówki od danych.
for rate in data['rates']:  # Pobiera kolejne notowania w kolejności zapisanej przez NBP.
    date = rate['effectiveDate']  # Odczytuje datę notowania.
    buy = f"{rate['bid']:.4f}"  # Zamienia kurs kupna na napis z czterema miejscami po kropce.
    sell = f"{rate['ask']:.4f}"  # Zamienia kurs sprzedaży na napis z czterema miejscami po kropce.
    print(f'{date:<16}{buy:<16}{sell}')  # Wypisuje datę i oba kursy w wyrównanym wierszu.
