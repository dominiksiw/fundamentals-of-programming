import random  # importuje modul potrzebny do programu

class Thermometer:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.is_on = False  # ustawia lub korzysta z atrybutu obiektu
        self.temperature = 0  # ustawia lub korzysta z atrybutu obiektu

    def turn_on(self):  # definiuje metode nalezaca do klasy
        self.is_on = True  # ustawia lub korzysta z atrybutu obiektu

    def turn_off(self):  # definiuje metode nalezaca do klasy
        self.is_on = False  # ustawia lub korzysta z atrybutu obiektu

    def measure(self):  # definiuje metode nalezaca do klasy
        self.temperature = round(random.uniform(34.0, 42.0), 1)  # ustawia lub korzysta z atrybutu obiektu

    def show_temperature(self):  # definiuje metode nalezaca do klasy
        message = f'Temperature: {self.temperature}C'  # przypisuje wartosc do zmiennej
        if self.temperature >= 41.0:  # sprawdza warunek
            message += ' (CRITICAL TEMPERATURE!!)'  # przypisuje wartosc do zmiennej
        elif self.temperature >= 37:  # sprawdza kolejny warunek
            message += ' (fever)'  # przypisuje wartosc do zmiennej
        print(message)  # wyswietla tekst lub wartosci w konsoli


