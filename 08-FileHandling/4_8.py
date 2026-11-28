# Zadanie 4.8. Wypisujemy nazwy plików z czteroznakowym rozszerzeniem.

from pathlib import Path  # Wczytuje klasę do obsługi ścieżek i rozszerzeń plików.

chapter_folder = Path(__file__).resolve().parent.parent  # Wyznacza katalog rozdziału zawierający dane.
file_path = chapter_folder / "files.txt"  # Buduje pełną ścieżkę do listy nazw plików.

with file_path.open("r", encoding="utf-8") as file:  # Otwiera listę plików i zamknie ją po odczycie.
    for line in file:  # Pobiera po jednej linii tekstu z pliku.
        filename = line.rstrip("\n")  # Usuwa znak końca linii z odczytanej nazwy.
        extension = Path(filename).suffix  # Odczytuje ostatnie rozszerzenie razem z kropką.
        if len(extension) == 5:  # Sprawdza, czy rozszerzenie ma kropkę i cztery znaki.
            print(filename)  # Wypisuje nazwę pliku spełniającą warunek.
