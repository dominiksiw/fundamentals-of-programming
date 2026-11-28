# Zadanie 5.13. Obliczamy wyrażenia w odwrotnej notacji polskiej (RPN) za pomocą stosu.
# W RPN operator stoi po liczbach. Przykłady do wpisania to 2 3 + =, 2 4 1 + * =,
# 2 3 + 4 5 + * = oraz 8 3 1 + / 3 2 - 4 + * =.
# Opis zapisu i algorytmu stosu: https://introcs.cs.princeton.edu/python/43stack/index.php

def apply_operator(stack, operator):  # Wykonuje działanie na dwóch liczbach ze szczytu stosu.
    if len(stack) < 2:  # Sprawdza, czy są co najmniej dwa argumenty.
        print('Enter two numbers before an operator.')  # Informuje o brakujących liczbach.
        return  # Kończy działanie bez zmiany stosu.
    if operator == '/' and stack[-1] == 0:  # Sprawdza, czy prawy argument dzielenia to zero.
        print('Cannot divide by zero.')  # Informuje o niedozwolonym działaniu.
        return  # Zachowuje liczby na stosie po błędzie.
    right = stack.pop()  # Pobiera prawy argument dodany jako ostatni.
    left = stack.pop()  # Pobiera lewy argument dodany wcześniej.
    if operator == '+':  # Rozpoznaje operator dodawania.
        result = left + right  # Dodaje oba argumenty.
    elif operator == '-':  # Rozpoznaje operator odejmowania.
        result = left - right  # Odejmuje prawy argument od lewego.
    elif operator == '*':  # Rozpoznaje operator mnożenia.
        result = left * right  # Mnoży oba argumenty.
    else:  # Obsługuje dzielenie jako ostatni dozwolony operator.
        result = left / right  # Dzieli lewy argument przez prawy.
    stack.append(result)  # Umieszcza wynik z powrotem na stosie.

def main():  # Definiuje działanie kalkulatora RPN.
    stack = []  # Tworzy pustą listę używaną jako stos liczb.
    while True:  # Pobiera kolejne liczby i znaki działań.
        try:  # Sprawdza, czy można odczytać kolejny wiersz.
            line = input('Enter RPN tokens (blank line to quit): ').strip()  # Wczytuje jeden token lub kilka tokenów rozdzielonych spacjami.
        except EOFError:  # Rozpoznaje koniec wejścia, np. podczas testu z pliku.
            break  # Kończy kalkulator po wyczerpaniu wejścia.
        if not line:  # Rozpoznaje pusty wiersz.
            break  # Kończy kalkulator po naciśnięciu samego Entera.
        for token in line.replace('–', '-').split():  # Czyta tokeny i normalizuje znak minusa z przykładu w poleceniu.
            if token == '=':  # Rozpoznaje polecenie wypisania wyniku.
                if len(stack) == 1:  # Sprawdza, czy na stosie znajduje się jeden końcowy wynik.
                    print('Result:', stack.pop())  # Zdejmuje i wypisuje wynik, zwalniając stos do następnego obliczenia.
                else:  # Obsługuje brak wyniku lub nieukończone wyrażenie.
                    print('An expression must leave one result.')  # Informuje, ile wyników powinno pozostać na stosie.
            elif token in ('+', '-', '*', '/'):  # Rozpoznaje jeden z dozwolonych operatorów.
                apply_operator(stack, token)  # Oblicza wynik działania i odkłada go na stos.
            else:  # Traktuje pozostały token jako potencjalną liczbę.
                try:  # Próbuje odczytać wartość liczbową.
                    stack.append(float(token))  # Zamienia token na liczbę i umieszcza ją na stosie.
                except ValueError:  # Rozpoznaje token, którego nie można zamienić na liczbę.
                    print(f'Invalid token: {token}')  # Zgłasza błąd i pozwala wczytywać dalej.

if __name__ == '__main__':  # Sprawdza, czy uruchomiono skrypt bezpośrednio.
    main()  # Uruchamia interaktywny kalkulator RPN.
