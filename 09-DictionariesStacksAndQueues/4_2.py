# Zadanie 4.2. Pliki są drukowane w takiej kolejności, w jakiej dodano je do kolejki.

from queue import Queue  # Importuje kolejkę działającą według zasady FIFO.

def main():  # Definiuje interaktywne zarządzanie kolejką drukowania.
    files_to_print = Queue()  # Tworzy pustą kolejkę nazw plików.
    while True:  # Wyświetla menu ponownie po zakończeniu każdej operacji.
        print('1. Add file to print')  # Pokazuje opcję dodania pliku.
        print('2. Print file')  # Pokazuje opcję obsługi pierwszego pliku.
        print('0. Quit')  # Pokazuje opcję zakończenia programu.
        menu = input('Select an option: ').strip()  # Wczytuje numer opcji.

        if menu == '1':  # Rozpoznaje dodanie pliku do kolejki.
            file_name = input('Enter file name to print: ').strip()  # Odczytuje nazwę pliku.
            if file_name:  # Sprawdza, czy wpisano nazwę.
                files_to_print.put(file_name)  # Dodaje plik na końcu kolejki.
            else:  # Obsługuje pustą nazwę.
                print('Enter a file name.')  # Prosi o podanie nazwy pliku.
        elif menu == '2':  # Rozpoznaje polecenie obsługi pierwszego pliku.
            if files_to_print.empty():  # Sprawdza, czy kolejka jest pusta.
                print('The print queue is empty.')  # Informuje, że żaden plik nie czeka.
            else:  # Obsługuje kolejkę, w której jest co najmniej jeden plik.
                file_to_print = files_to_print.get()  # Zdejmuje z początku plik, który czeka najdłużej.
                print(f'File {file_to_print} is currently being printed. Please wait!')  # Symuluje drukowanie komunikatem.
        elif menu == '0':  # Rozpoznaje opcję zakończenia programu.
            break  # Wychodzi z pętli menu.
        else:  # Obsługuje numer, którego nie ma w menu.
            print('Invalid option.')  # Informuje o błędnym wyborze.

if __name__ == '__main__':  # Sprawdza, czy ten plik został wywołany bezpośrednio.
    main()  # Otwiera menu kolejki plików.
