class TaxiRide:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, rate_per_km):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.rate_per_km = rate_per_km # value in € (e.g. €2)  # ustawia lub korzysta z atrybutu obiektu
        self.distance = 0  # ustawia lub korzysta z atrybutu obiektu
        self.fare = 0  # ustawia lub korzysta z atrybutu obiektu

    def calculate_fare(self, distance):  # definiuje metode nalezaca do klasy
        self.distance = distance  # ustawia lub korzysta z atrybutu obiektu
        self.fare = self.distance * self.rate_per_km  # ustawia lub korzysta z atrybutu obiektu

    def print_receipt(self):               # nowa metoda  # definiuje metode nalezaca do klasy
        print('TAXI RECEIPT')  # wyswietla tekst lub wartosci w konsoli
        print(f'Distance: {self.distance} km')  # wyswietla tekst lub wartosci w konsoli
        print(f'Rate: €{self.rate_per_km}/km')  # wyswietla tekst lub wartosci w konsoli
        print(f'Fare: €{self.fare}')  # wyswietla tekst lub wartosci w konsoli
        print()  # wyswietla tekst lub wartosci w konsoli


def main():  # definiuje metode nalezaca do klasy
    ride1 = TaxiRide(2)  # wywoluje metode lub korzysta z obiektu
    ride1.calculate_fare(10)  # wywoluje metode lub korzysta z obiektu
    ride1.print_receipt()  # wywoluje metode lub korzysta z obiektu

    ride2 = TaxiRide(3)  # wywoluje metode lub korzysta z obiektu
    ride2.calculate_fare(5)  # wywoluje metode lub korzysta z obiektu
    ride2.print_receipt()  # wywoluje metode lub korzysta z obiektu

if __name__ == "__main__":  # sprawdza, czy plik jest uruchamiany bezposrednio
    main()  # uruchamia glowna funkcje programu
