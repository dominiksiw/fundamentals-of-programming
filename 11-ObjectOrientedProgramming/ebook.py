# ebook.py
class EBook:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, title, author, pages):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.title = title  # ustawia lub korzysta z atrybutu obiektu
        self.author = author  # ustawia lub korzysta z atrybutu obiektu
        self.pages = pages  # ustawia lub korzysta z atrybutu obiektu
        self.current_page = 1  # ustawia lub korzysta z atrybutu obiektu
        self.is_open = False  # ustawia lub korzysta z atrybutu obiektu

    def open(self):  # definiuje metode nalezaca do klasy
        self.is_open = True  # ustawia lub korzysta z atrybutu obiektu

    def close(self):  # definiuje metode nalezaca do klasy
        self.is_open = False  # ustawia lub korzysta z atrybutu obiektu

    def next_page(self):  # definiuje metode nalezaca do klasy
        if self.is_open:  # sprawdza warunek
            if self.current_page < self.pages:  # sprawdza warunek
                self.current_page += 1  # ustawia lub korzysta z atrybutu obiektu
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            print('Book is closed.')  # wyswietla tekst lub wartosci w konsoli

    def previous_page(self):  # definiuje metode nalezaca do klasy
        if self.is_open:  # sprawdza warunek
            if self.current_page > 1:  # sprawdza warunek
                self.current_page -= 1  # ustawia lub korzysta z atrybutu obiektu
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            print('Book is closed.')  # wyswietla tekst lub wartosci w konsoli

    def show_status(self):  # definiuje metode nalezaca do klasy
        print(f'{self.title} by {self.author}, page {self.current_page}/{self.pages}')  # wyswietla tekst lub wartosci w konsoli
