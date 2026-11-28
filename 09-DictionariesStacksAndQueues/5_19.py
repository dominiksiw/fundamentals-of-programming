# Zadanie 5.19. Podsumowujemy pokoje oraz liczbę i wartość rezerwacji hotelowych.

import json  # Wczytuje narzędzia do odczytu JSON.
from decimal import Decimal  # Udostępnia dokładne działania na kwotach dziesiętnych.
from pathlib import Path  # Udostępnia budowanie ścieżek do plików.


def read_reservations(file_path):  # Przyjmuje ścieżkę do pliku z rezerwacjami.
    with file_path.open('r', encoding='utf-8') as file:  # Otwiera wskazany plik do odczytu.
        data = json.load(file, parse_float=Decimal)  # Odczytuje dane i zachowuje dokładne wartości dziesiętne.
    return data['reservations']  # Zwraca listę rezerwacji spod klucza reservations.


def room_count(reservations):  # Przyjmuje listę rezerwacji do ustalenia liczby pokoi.
    room_numbers = {reservation['room_number'] for reservation in reservations}  # Zbiera numery pokoi w zbiorze, który pomija duplikaty.
    return len(room_numbers)  # Zwraca liczbę różnych pokoi występujących w pliku.


def reservation_summary(reservations, paid):  # Przyjmuje rezerwacje oraz status płatności do sprawdzenia.
    count = 0  # Ustawia licznik pasujących rezerwacji na zero.
    total = Decimal('0')  # Ustawia początkową sumę kwot na dokładne zero.
    for reservation in reservations:  # Odczytuje po kolei wszystkie rezerwacje.
        if reservation['paid'] == paid:  # Wybiera rezerwacje z podanym statusem.
            count += 1  # Dolicza jedną rezerwację do licznika.
            total += reservation['nights'] * reservation['price_per_night']  # Dolicza iloczyn liczby nocy i ceny za noc.
    return count, total  # Zwraca liczbę rezerwacji i ich łączną wartość.


if __name__ == '__main__':  # Wypisuje zestawienie po bezpośrednim uruchomieniu pliku.
    input_file = Path(__file__).resolve().parent.parent / 'reservations.json'  # Wskazuje plik z rezerwacjami.
    reservations = read_reservations(input_file)  # Wczytuje listę rezerwacji z pliku.
    paid_count, paid_total = reservation_summary(reservations, True)  # Oblicza podsumowanie opłaconych rezerwacji.
    unpaid_count, unpaid_total = reservation_summary(reservations, False)  # Oblicza podsumowanie nieopłaconych rezerwacji.
    print(f'Number of rooms: {room_count(reservations)}')  # Pokazuje liczbę różnych pokoi w pliku.
    print(f'Number of paid reservations: {paid_count}')  # Pokazuje liczbę rezerwacji opłaconych.
    print(f'Number of unpaid reservations: {unpaid_count}')  # Pokazuje liczbę rezerwacji nieopłaconych.
    print(f'Total value of paid reservations: {paid_total:.2f}')  # Pokazuje sumę opłaconych rezerwacji z dwoma miejscami po kropce.
    print(f'Total value of unpaid reservations: {unpaid_total:.2f}')  # Pokazuje sumę nieopłaconych rezerwacji z dwoma miejscami po kropce.
