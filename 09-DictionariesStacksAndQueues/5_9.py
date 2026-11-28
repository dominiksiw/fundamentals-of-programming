# Zadanie 5.9. Grupowanie pojazdów według pierwszej litery tablicy rejestracyjnej.

import csv  # Wczytuje moduł odczytujący dane zapisane w formacie CSV.
from pathlib import Path  # Wczytuje narzędzie do budowania ścieżek do plików.

chapter_dir = Path(__file__).resolve().parent.parent  # Wskazuje katalog rozdziału, w którym są dane z polecenia.
with (chapter_dir / "province.csv").open(encoding="utf-8-sig", newline="") as province_file:  # Otwiera tabelę liter i nazw województw.
    provinces = {}  # Tworzy słownik nazw indeksowanych literą z tablicy.
    for row in csv.DictReader(province_file):  # Odczytuje kolejne wiersze CSV według nagłówków kolumn.
        provinces[row["Letter"]] = row["Name"]  # Kojarzy literę z nazwą województwa.

counts = dict.fromkeys(provinces, 0)  # Ustawia licznik każdego województwa na zero.
with (chapter_dir / "vehicle.txt").open(encoding="utf-8-sig") as vehicle_file:  # Otwiera zapis tablic rejestracyjnych.
    for line in vehicle_file:  # Odczytuje kolejne wiersze z tablicami.
        prefix = line.strip()[:1].upper()  # Usuwa skrajne białe znaki i pobiera pierwszą literę jako wielką.
        if prefix in counts:  # Sprawdza, czy litera odpowiada województwu z tabeli.
            counts[prefix] += 1  # Zwiększa licznik pojazdów przypisanych do województwa.

for prefix, province in provinces.items():  # Pobiera literę i nazwę każdego województwa w kolejności z CSV.
    print(f"{province}: {counts[prefix]}")  # Wyświetla nazwę województwa i jego licznik.
