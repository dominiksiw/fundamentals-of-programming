# Zadanie 4.3. Obsługujemy błąd podczas próby otwarcia nieistniejącego pliku.
# read_file.py przerywa działanie błędem FileNotFoundError.
# read_file_try_except.py przechwytuje błąd i wyświetla komunikat.

from pathlib import Path  # Udostępnia sposób budowania ścieżki do pliku.

file_name = Path(__file__).resolve().parent.parent / 'xyz.txt'  # Wskazuje przykładowy brakujący plik w folderze rozdziału.

try:  # Obejmuje instrukcje, przy których może wystąpić błąd.
    with file_name.open(encoding='utf-8') as file:  # Próbuje otworzyć plik i zapewnia jego późniejsze zamknięcie.
        print(file.read(), end='')  # Wypisuje tekst, jeśli plik istnieje i dał się odczytać.
except FileNotFoundError:  # Obsługuje konkretnie sytuację, w której pliku brakuje.
    print(f'Hey! The file {file_name.name} does not exist.')  # Podaje nazwę brakującego pliku.
print('The program continues.')  # Pokazuje, że program wykonał kolejną instrukcję po obsłużeniu błędu.
