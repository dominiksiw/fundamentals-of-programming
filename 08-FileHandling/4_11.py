# Zadanie 4.11. Obliczamy kwadraty i sześciany liczb od 1 do 100.

from pathlib import Path  # Wczytuje klasę do budowania ścieżek do plików.

output_path = Path(__file__).resolve().parent / "powers.txt"  # Wybiera plik wynikowy obok skryptu.

with output_path.open("w", encoding="utf-8") as file:  # Tworzy plik wynikowy lub zastępuje jego poprzednią zawartość.
    for number in range(1, 101):  # Przechodzi po liczbach od 1 do 100 włącznie.
        square = number ** 2  # Oblicza drugą potęgę bieżącej liczby.
        cube = number ** 3  # Oblicza trzecią potęgę bieżącej liczby.
        line = f"{number},{square},{cube}"  # Łączy liczbę i jej potęgi w wiersz oddzielony przecinkami.
        print(line)  # Wypisuje wiersz na ekranie.
        file.write(line + "\n")  # Zapisuje ten sam wiersz z końcem linii w pliku.
