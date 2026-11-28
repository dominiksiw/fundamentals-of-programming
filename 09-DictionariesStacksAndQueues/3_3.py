# Zadanie 3.3. Sprawdzamy, czy wyrażenie ma poprawnie zagnieżdżone nawiasy.

from queue import LifoQueue  # Importuje stos do zapamiętywania nawiasów otwierających.

def brackets_ok(expression):  # Przyjmuje wyrażenie jako napis i zwraca wynik sprawdzenia.
    opening_stack = LifoQueue()  # Tworzy pusty stos niezamkniętych nawiasów.
    matching = {')': '(', '}': '{', ']': '['}  # Przypisuje każdemu nawiasowi zamykającemu pasujący nawias otwierający.
    for character in expression:  # Sprawdza wszystkie znaki od lewej do prawej.
        if character in matching.values():  # Rozpoznaje jeden z trzech znaków otwierających.
            opening_stack.put(character)  # Zapamiętuje nawias na szczycie stosu.
        elif character in matching:  # Rozpoznaje nawias zamykający i pomija pozostałe znaki.
            if opening_stack.empty():  # Sprawdza, czy istnieje nawias otwierający do zamknięcia.
                return False  # Odrzuca zamknięcie bez nawiasu otwierającego.
            if opening_stack.get() != matching[character]:  # Porównuje zdjęty nawias z wymaganym nawiasem otwierającym.
                return False  # Odrzuca błędny rodzaj zamknięcia.
    return opening_stack.empty()  # Zwraca True, jeśli wszystkie otwarte nawiasy zostały zamknięte.

if __name__ == '__main__':  # Uruchamia przykłady przy bezpośrednim wywołaniu skryptu.
    expression1 = '[(2+3)*4+5]/6-{(7*8)+[4]}'  # Podaje wyrażenie z prawidłowymi nawiasami.
    expression2 = '[(2+3]/4)'  # Podaje wyrażenie z niewłaściwą kolejnością zamykania.
    expression3 = '(2-3*4+(5/6)'  # Podaje wyrażenie z brakującym zamknięciem.
    for expression in [expression1, expression2, expression3]:  # Sprawdza po kolei trzy przykłady z polecenia.
        print(f'{expression}: {brackets_ok(expression)}')  # Wypisuje wyrażenie i wynik True albo False.
