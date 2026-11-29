class Phone:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self,battery_level,is_on,volume):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.battery_level = battery_level  # ustawia lub korzysta z atrybutu obiektu
        self.is_on = is_on  # ustawia lub korzysta z atrybutu obiektu
        self.volume = volume  # ustawia lub korzysta z atrybutu obiektu

    def turn_on(self):  # definiuje metode nalezaca do klasy
        self.is_on = True  # ustawia lub korzysta z atrybutu obiektu

    def charge(self, amount):  # definiuje metode nalezaca do klasy
        self.battery_level += amount  # ustawia lub korzysta z atrybutu obiektu

    def set_volume(self):  # definiuje metode nalezaca do klasy
        level = int(input("Enter a volume level: "))  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        self.volume += level  # ustawia lub korzysta z atrybutu obiektu
       


def main():  # definiuje metode nalezaca do klasy
    phone = Phone(  # wywoluje metode lub korzysta z obiektu
        45,True,20  # wykonuje instrukcje kodu
    )  # wykonuje instrukcje kodu
    phone.turn_on()  # wywoluje metode lub korzysta z obiektu
    phone.charge(27)  # wywoluje metode lub korzysta z obiektu
    phone.set_volume()  # wywoluje metode lub korzysta z obiektu
    print(f'Phone is on: {phone.is_on}, Battery: {phone.battery_level}, Volume: {phone.volume}')  # wyswietla tekst lub wartosci w konsoli
    
    
    
if __name__ =="__main__":  # sprawdza, czy plik jest uruchamiany bezposrednio
    main()  # uruchamia glowna funkcje programu
        
