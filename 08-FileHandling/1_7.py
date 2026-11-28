# Zadanie 1.7. Obliczamy liczbę samochodów zaparkowanych w ciągu pięciu dni.

from pathlib import Path  # Importuje klasę do tworzenia ścieżek do plików.


def read_from_file(name):  # Definiuje funkcję wczytującą tekst ze wskazanego pliku.
    with open(name, 'r', encoding='utf-8') as file:  # Otwiera plik do odczytu.
        content = file.read()  # Pobiera zawartość pliku jako napis.
    return content  # Zwraca odczytany napis po zamknięciu pliku.


if __name__ == '__main__':  # Uruchamia obliczenia po bezpośrednim uruchomieniu skryptu.
    file_path = Path(__file__).resolve().parent.parent / 'car_park.txt'  # Wskazuje plik z dziennymi liczbami samochodów.
    file_content = read_from_file(file_path)  # Odczytuje wszystkie dane z pliku.
    file_lines = file_content.splitlines()  # Zmienia napis w listę dziennych wpisów.
    total = 0  # Ustawia początkową sumę samochodów.
    for line in file_lines:  # Pobiera kolejny dzienny wpis.
        total += int(line)  # Zamienia wpis na liczbę całkowitą i dodaje ją do sumy.
    print('Total cars parked:', total)  # Wypisuje łączną liczbę samochodów.