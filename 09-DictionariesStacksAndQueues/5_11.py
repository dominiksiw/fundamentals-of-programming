# Zadanie 5.11. Dopisywanie jednego głosu do wyników zapisanych w pliku JSON.

import json  # Wczytuje narzędzia do odczytu i zapisu danych w formacie JSON.
from pathlib import Path  # Wczytuje narzędzie do budowania ścieżek do plików.

def main():  # Grupuje odczyt poprzednich głosów, pobranie nazwiska i zapis wyniku.
    voting_path = Path(__file__).resolve().with_name("voting.json")  # Wskazuje plik z wynikami obok skryptu.
    try:  # Rozpoczyna od próby odczytania dotychczasowych wyników.
        with voting_path.open(encoding="utf-8") as voting_file:  # Otwiera istniejący plik do odczytu.
            votes = json.load(voting_file)  # Wczytuje obiekt JSON ze zliczeniami kandydatów.
    except FileNotFoundError:  # Obsługuje pierwsze uruchomienie, gdy pliku jeszcze nie ma.
        votes = {}  # Zaczyna od pustego słownika, ponieważ wcześniej nie oddano głosów.
    except (OSError, ValueError) as error:  # Obsługuje błąd odczytu, kodowania lub składni danych.
        print(f"Cannot read voting results: {error}")  # Informuje o przyczynie błędu.
        return  # Kończy działanie przed próbą zapisu.
    if not isinstance(votes, dict):  # Sprawdza, czy JSON zawiera obiekt z parami kandydat i licznik.
        print("Voting results must be a JSON object.")  # Informuje o niewłaściwej strukturze.
        return  # Kończy działanie z zachowaniem dotychczasowego pliku.
    for count in votes.values():  # Przegląda wszystkie odczytane liczniki głosów.
        if type(count) is not int or count < 0:  # Sprawdza, czy każdy licznik jest nieujemną liczbą całkowitą.
            print("Vote counts must be non-negative integers.")  # Informuje o błędnym liczniku w pliku.
            return  # Przerywa działanie przed zmianą danych.

    person_name = input("Name of the person you are voting for: ").strip()  # Wczytuje nazwę osoby i usuwa skrajne spacje.
    if not person_name:  # Sprawdza, czy użytkownik podał nazwę osoby.
        print("No candidate name provided.")  # Informuje o braku nazwy.
        return  # Kończy działanie przed dopisaniem głosu.

    votes[person_name] = votes.get(person_name, 0) + 1  # Zwiększa licznik podanej osoby lub ustawia go na jeden.
    temporary_path = voting_path.with_suffix(".json.tmp")  # Wyznacza plik, w którym najpierw powstanie nowy wynik.
    try:  # Próbuje zapisać nową treść przed zastąpieniem poprzedniego pliku.
        with temporary_path.open("w", encoding="utf-8") as voting_file:  # Otwiera plik tymczasowy do zapisu.
            json.dump(votes, voting_file, ensure_ascii=False, indent=4)  # Zapisuje dane czytelnie i zachowuje polskie znaki.
            voting_file.write("\n")  # Dopisuje znak końca wiersza na końcu pliku.
        temporary_path.replace(voting_path)  # Podmienia plik wynikowy po zakończeniu pełnego zapisu.
    except OSError as error:  # Obsługuje odmowę zapisu lub podmiany pliku.
        print(f"Cannot save voting results: {error}")  # Informuje, dlaczego głos nie został zapisany.
        return  # Kończy działanie przed potwierdzeniem głosu.
    print(f"{person_name}: {votes[person_name]}")  # Potwierdza głos i wypisuje nowy stan licznika.

if __name__ == "__main__":  # Wykonuje program tylko przy bezpośrednim uruchomieniu pliku.
    main()  # Uruchamia rejestrację głosu.
