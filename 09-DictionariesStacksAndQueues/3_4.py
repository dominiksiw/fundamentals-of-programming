# Zadanie 3.4. Zamieniamy liczbę naturalną na zapis binarny za pomocą stosu.

from queue import LifoQueue  # Importuje stos do odwrócenia kolejności reszt z dzielenia.

def to_binary(number):  # Przyjmuje liczbę całkowitą i zwraca jej zapis binarny.
    if number < 0:  # Rozpoznaje liczbę spoza zakresu zadania.
        raise ValueError('Enter a nonnegative integer.')  # Informuje, że potrzebna jest liczba nieujemna.
    if number == 0:  # Sprawdza przypadek, dla którego pętla dzielenia się nie wykona.
        return '0'  # Zwraca zapis binarny zera.

    remainders = LifoQueue()  # Tworzy pusty stos reszt z dzielenia.
    while number > 0:  # Dzieli liczbę tak długo, aż część całkowita będzie zerem.
        remainders.put(number % 2)  # Zapisuje na stosie resztę, czyli 0 albo 1.
        number //= 2  # Zastępuje liczbę całkowitym wynikiem dzielenia przez dwa.

    digits = []  # Przygotowuje listę cyfr w kolejności wyświetlania.
    while not remainders.empty():  # Pobiera reszty w kolejności odwrotnej do ich zapisu.
        digits.append(str(remainders.get()))  # Zdejmuje cyfrę ze stosu i zamienia ją na napis.
    return ''.join(digits)  # Łączy cyfry bez separatora w końcowy zapis binarny.

if __name__ == '__main__':  # Rozpoczyna wczytywanie danych przy bezpośrednim wywołaniu skryptu.
    try:  # Próbuje wczytać i przekonwertować liczbę.
        number = int(input('Natural number: '))  # Czyta tekst z klawiatury i zamienia go na liczbę całkowitą.
        print('Binary number:', to_binary(number))  # Wypisuje zapis binarny wczytanej liczby.
    except ValueError:  # Przechwytuje niepoprawny tekst lub niedozwoloną liczbę ujemną.
        print('Enter a nonnegative integer.')  # Informuje, jakie dane można wprowadzić.
