# Plik do zadania 3.2. Przeglądarka zapamiętuje poprzednie strony na stosie.

from queue import LifoQueue  # Udostępnia stos, z którego wracamy do ostatniej odwiedzonej strony.

def main():  # Definiuje działanie symulatora przeglądarki.
    visited_websites = LifoQueue()  # Tworzy stos historii odwiedzonych stron.
    visited_websites.put('instagram.com')  # Dodaje najstarszą przykładową stronę do historii.
    visited_websites.put('uek.krakow.pl')  # Dodaje drugą stronę nad pierwszą.
    visited_websites.put('microsoft.com')  # Dodaje najnowszą stronę na szczycie stosu.
    current_website = ''  # Na początku żadna strona nie jest aktualnie otwarta.

    while True:  # Obsługuje polecenia aż do próby cofnięcia przy pustej historii.
        website = input('Enter website name (0 for back): ').strip()  # Pobiera polecenie i usuwa spacje z jego brzegów.
        if website == '0':  # Rozpoznaje przycisk Wstecz.
            if visited_websites.empty():  # Sprawdza, czy jest jeszcze wcześniejsza strona.
                print('No more websites in history.')  # Informuje, że historia została wyczerpana.
                break  # Kończy symulację.
            print('<-- Going back to a previously visited website')  # Informuje o cofnięciu do poprzedniej strony.
            current_website = visited_websites.get()  # Zdejmuje z historii stronę odwiedzoną najpóźniej.
        elif website:  # Rozpoznaje niepusty adres nowej strony.
            if current_website:  # Sprawdza, czy aktualną stronę można dodać do historii.
                visited_websites.put(current_website)  # Zapamiętuje opuszczaną stronę na szczycie stosu.
            current_website = website  # Otwiera nową stronę.
        else:  # Obsługuje wpisanie samego Entera.
            continue  # Wraca do pytania o polecenie.
        print('You are currently viewing:', current_website)  # Wypisuje adres aktualnie otwartej strony.
        print()  # Oddziela kolejne operacje pustym wierszem.

if __name__ == '__main__':  # Sprawdza, czy uruchomiono bezpośrednio plik back.py.
    main()  # Uruchamia symulację przeglądarki.
