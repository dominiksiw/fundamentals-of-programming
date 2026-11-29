# class definition
class Book():  # definiuje klase, czyli wzorzec obiektu
    def __init__(self,title,author,pages,price):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.title = title  # ustawia lub korzysta z atrybutu obiektu
        self.author = author  # ustawia lub korzysta z atrybutu obiektu
        self.pages = pages  # ustawia lub korzysta z atrybutu obiektu
        self.current_page = 1  # ustawia lub korzysta z atrybutu obiektu
        self.is_open = False  # ustawia lub korzysta z atrybutu obiektu
        self.price = price  # ustawia lub korzysta z atrybutu obiektu

    def open(self):  # definiuje metode nalezaca do klasy
        self.is_open = True  # ustawia lub korzysta z atrybutu obiektu
    
    def close(self):  # definiuje metode nalezaca do klasy
        self.is_open = False  # ustawia lub korzysta z atrybutu obiektu
    
    def change_page(self,page):  # definiuje metode nalezaca do klasy
        self.current_page = page  # ustawia lub korzysta z atrybutu obiektu

    def display_info(self):  # definiuje metode nalezaca do klasy
        print(f"My favourite book is {self.title}.")  # wyswietla tekst lub wartosci w konsoli
        print(f"Written by {self.author}.")  # wyswietla tekst lub wartosci w konsoli
        print(f"This book has {self.pages} pages.")  # wyswietla tekst lub wartosci w konsoli
        print(f"Price: {self.price}.")  # wyswietla tekst lub wartosci w konsoli
        if self.is_open:  # sprawdza warunek
            print(f"I am just reading the book, page {self.current_page}.")  # wyswietla tekst lub wartosci w konsoli
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            print("I am going to read the book later.")  # wyswietla tekst lub wartosci w konsoli


def main():  # definiuje metode nalezaca do klasy
    # object creation based on the Book class
    favourite_book = Book(  # przypisuje wartosc do zmiennej
        "Harry Potter and the Philosopher's Stone",  # wykonuje instrukcje kodu
        "J. K. Rowling", 223,48)  # wykonuje instrukcje kodu

    # object manipulation
    favourite_book.open()  # wykonuje instrukcje kodu
    favourite_book.change_page(15)  # wykonuje instrukcje kodu
    favourite_book.display_info()  # wykonuje instrukcje kodu
    favourite_book.close()  # wykonuje instrukcje kodu

if __name__ =="__main__":  # sprawdza, czy plik jest uruchamiany bezposrednio
    main()  # uruchamia glowna funkcje programu
