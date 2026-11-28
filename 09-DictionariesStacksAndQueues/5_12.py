# Zadanie 5.12. Odwracamy tekst przez odkładanie znaków na stos i zdejmowanie ich od końca.

def reverse_text(text):  # Przyjmuje napis do odwrócenia.
    stack = []  # Tworzy pustą listę używaną jako stos.
    for character in text:  # Czyta kolejne znaki od lewej do prawej.
        stack.append(character)  # Odkłada każdy znak na końcu listy, czyli na szczycie stosu.
    reversed_characters = []  # Tworzy listę na znaki w odwrotnej kolejności.
    while stack:  # Zdejmuje znaki, dopóki stos nie jest pusty.
        reversed_characters.append(stack.pop())  # Dodaje ostatnio odłożony znak do wyniku.
    return ''.join(reversed_characters)  # Łączy wszystkie znaki w jeden napis.

if __name__ == '__main__':  # Wykonuje część interaktywną przy bezpośrednim uruchomieniu.
    text = input('Enter text: ')  # Pobiera tekst wraz z ewentualnymi odstępami.
    print('Reversed text:', reverse_text(text))  # Wypisuje tekst w odwrotnej kolejności.
