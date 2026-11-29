class BankAccount:  # definiuje klase, czyli wzorzec obiektu
    def __init__ (self, account_number):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.balance = 0  # ustawia lub korzysta z atrybutu obiektu
        self.account_number = account_number  # ustawia lub korzysta z atrybutu obiektu

    def show_balance(self):  # definiuje metode nalezaca do klasy
        print(f"Bank Account No: {self.account_number}")  # wyswietla tekst lub wartosci w konsoli
        print(f"Balance: PLN {self.balance:.2f}".replace(".", ","))  # wyswietla tekst lub wartosci w konsoli
    
    def deposit(self, amount):  # definiuje metode nalezaca do klasy
        self.balance += amount  # ustawia lub korzysta z atrybutu obiektu
    
    def withdraw(self, amount):  # definiuje metode nalezaca do klasy
        if self.balance < amount:  # sprawdza warunek
            print("Insufficient funds on the account")  # wyswietla tekst lub wartosci w konsoli
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            self.balance -= amount  # ustawia lub korzysta z atrybutu obiektu
            
        
