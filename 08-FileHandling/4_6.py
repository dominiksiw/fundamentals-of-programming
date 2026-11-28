# Zadanie 4.6. Zliczamy wiersze, znaki i słowa we wskazanym pliku tekstowym.
# Podaj nazwę pliku z bieżącego katalogu lub pełną ścieżkę do pliku UTF-8.
# Przykładowe pliki do sprawdzenia programu:
# https://www.rfc-editor.org/rfc/rfc20.txt
# https://www.rfc-editor.org/rfc/rfc1149.txt
# https://www.rfc-editor.org/rfc/rfc2324.txt

from pathlib import Path  # Udostępnia obiekt reprezentujący ścieżkę pliku.

def count_file(path):  # Przyjmuje ścieżkę do pliku do zliczenia.
    lines = 0  # Ustawia początkową liczbę wierszy.
    characters = 0  # Ustawia początkową liczbę znaków.
    words = 0  # Ustawia początkową liczbę słów.
    with path.open(encoding='utf-8-sig') as file:  # Otwiera plik UTF-8 i pomija znacznik kodowania, jeśli występuje.
        for line in file:  # Odczytuje kolejno fizyczne wiersze pliku.
            lines += 1  # Dodaje jeden również dla pustego wiersza.
            characters += len(line)  # Dolicza znaki wiersza wraz ze spacjami i ewentualnym znakiem nowej linii.
            words += len(line.split())  # Rozdziela wiersz na słowa po białych znakach i dolicza ich liczbę.
    return lines, characters, words  # Zwraca trzy wyniki w ustalonej kolejności.


if __name__ == '__main__':  # Wczytuje ścieżkę i wyświetla wynik przy bezpośrednim uruchomieniu.
    path = Path(input('File name: ').strip()).expanduser()  # Odczytuje nazwę lub ścieżkę i rozwija skrót ~ do katalogu użytkownika.
    try:  # Uruchamia zliczanie z obsługą błędów odczytu.
        lines, characters, words = count_file(path)  # Pobiera trzy liczniki wyliczone przez funkcję.
    except FileNotFoundError:  # Rozpoznaje nieistniejącą ścieżkę.
        print('File not found.')  # Informuje o braku pliku bez przerywania programu wyjątkiem.
    except UnicodeDecodeError:  # Rozpoznaje dane zapisane w kodowaniu innym niż oczekiwane.
        print('The file could not be read as UTF-8 text.')  # Wypisuje komunikat o kodowaniu tekstu.
    except OSError as error:  # Obsługuje inne błędy odczytu, np. brak dostępu.
        print(f'Could not read the file: {error}')  # Pokazuje przyczynę kłopotu z odczytem.
    else:  # Wykonuje się po poprawnym odczycie pliku.
        print('Number of lines:', lines)  # Wyświetla liczbę wierszy.
        print('Number of characters:', characters)  # Wyświetla liczbę znaków.
        print('Number of words:', words)  # Wyświetla liczbę fragmentów oddzielonych białymi znakami.
