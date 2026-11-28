# Zadanie 1.6. Filtrujemy książkę telefoniczną według pierwszej litery imienia.

phone_book = {  # Tworzy słownik przypisujący numery telefonów do imion.
    'John': '555-1234',  # Zapisuje numer Johna.
    'David': '555-5678',  # Zapisuje numer Davida.
    'Bob': '555-8765',  # Zapisuje numer Boba.
    'Charlie': '555-4321',  # Zapisuje numer Charliego.
    'Diana': '555-9876',  # Zapisuje numer Diany.
    'Eve': '555-6543',  # Zapisuje numer Eve.
    'Frank': '555-3456',  # Zapisuje numer Franka.
    'Grace': '555-7890',  # Zapisuje numer Grace.
    'Hank': '555-1111',  # Zapisuje numer Hanka.
    'Ivy': '555-2222',  # Zapisuje numer Ivy.
    'Jack': '555-3333',  # Zapisuje numer Jacka.
    'Daniel': '555-4444',  # Zapisuje numer Daniela.
    'Liam': '555-5555',  # Zapisuje numer Liama.
    'Mia': '555-6666',  # Zapisuje numer Mii.
    'Nina': '555-7777',  # Zapisuje numer Niny.
    'Oscar': '555-8888',  # Zapisuje numer Oscara.
    'Paul': '555-9999',  # Zapisuje numer Paula.
    'Dominic': '555-1010',  # Zapisuje numer Dominica.
    'Rachel': '555-2020',  # Zapisuje numer Rachel.
    'Sam': '555-3030',  # Zapisuje numer Sama.
}  # Kończy książkę telefoniczną.

for name, number in phone_book.items():  # Pobiera kolejne imiona razem z ich numerami.
    if name.startswith('D'):  # Sprawdza, czy imię zaczyna się od wielkiej litery D.
        print(f'{name}: {number}')  # Wypisuje imię i telefon pasującej osoby.
