# Zadanie 3.5. Sprawdzamy login i hasło przy użyciu wyrażeń regularnych.
# Zakresy a-z i A-Z w tym ćwiczeniu oznaczają litery alfabetu angielskiego.

import re  # Wczytuje funkcje do dopasowywania wzorców.

def valid_username(username):  # Przyjmuje nazwę użytkownika do sprawdzenia.
    return re.fullmatch(r'[a-z]{6,}', username) is not None  # Wymaga co najmniej sześciu małych liter w całym napisie.


def valid_password(password):  # Przyjmuje hasło do sprawdzenia.
    return re.fullmatch(r'[a-zA-Z0-9_]{8,}', password) is not None  # Wymaga co najmniej ośmiu dozwolonych znaków.


if __name__ == '__main__':  # Wczytuje dane przy bezpośrednim uruchomieniu pliku.
    username = input('Enter username: ')  # Odczytuje nazwę użytkownika z klawiatury.
    password = input('Enter password: ')  # Odczytuje tekst do sprawdzenia jako hasło.
    if valid_username(username) and valid_password(password):  # Wymaga jednocześnie poprawnego loginu i hasła.
        print('Username and password are valid.')  # Informuje o spełnieniu obu warunków.
    else:  # Wykonuje się, gdy któryś z warunków nie jest spełniony.
        print('Username or password is invalid.')  # Informuje o wyniku bez wyświetlania podanego hasła.
