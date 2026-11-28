# Zadanie 5.14. Urząd wydaje kolejne bilety i obsługuje klientów w kolejności przyjścia.

from queue import Queue  # Importuje kolejkę, która udostępnia najstarszy oczekujący bilet jako pierwszy.

def main():  # Definiuje interaktywne wydawanie i wywoływanie biletów.
    tickets = Queue()  # Tworzy pustą kolejkę oczekujących biletów.
    next_number = 1  # Ustawia pierwszy numer do wydania.
    while True:  # Wyświetla menu do momentu wybrania opcji zakończenia.
        print('1. New customer')  # Pokazuje opcję wydania biletu.
        print('2. Serve next customer')  # Pokazuje opcję obsługi kolejnego klienta.
        print('0. Quit')  # Pokazuje opcję zakończenia programu.
        option = input('Select an option: ').strip()  # Pobiera wybraną opcję.

        if option == '1':  # Rozpoznaje zgłoszenie nowego klienta.
            tickets.put(next_number)  # Dodaje nowy numer na końcu kolejki.
            print(f'Ticket number: {next_number}')  # Wypisuje przydzielony numer biletu.
            next_number += 1  # Przygotowuje większy o jeden numer dla następnego klienta.
        elif option == '2':  # Rozpoznaje wywołanie klienta do obsługi.
            if tickets.empty():  # Sprawdza, czy istnieje oczekujący bilet.
                print('No customers are waiting.')  # Informuje o pustej kolejce.
            else:  # Obsługuje sytuację, w której klient czeka.
                number = tickets.get()  # Pobiera najstarszy oczekujący numer z początku kolejki.
                print(f'Now serving ticket: {number}')  # Wypisuje numer klienta wezwanego do obsługi.
        elif option == '0':  # Rozpoznaje polecenie zakończenia.
            break  # Opuszcza pętlę menu.
        else:  # Obsługuje nierozpoznaną opcję.
            print('Invalid option.')  # Informuje o błędnym wyborze.

if __name__ == '__main__':  # Sprawdza, czy skrypt został uruchomiony samodzielnie.
    main()  # Uruchamia system kolejkowy urzędu.
