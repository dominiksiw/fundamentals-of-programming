# statistics_class.py
class Statistics:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.numbers = []  # ustawia lub korzysta z atrybutu obiektu

    def add_number(self, number):  # definiuje metode nalezaca do klasy
        self.numbers.append(number)  # ustawia lub korzysta z atrybutu obiektu

    def show_numbers(self):  # definiuje metode nalezaca do klasy
        print('Numbers:', ' '.join(str(n) for n in self.numbers))  # wyswietla tekst lub wartosci w konsoli

    def maximum(self):  # definiuje metode nalezaca do klasy
        return max(self.numbers)  # zwraca wynik z metody

    def minimum(self):  # definiuje metode nalezaca do klasy
        return min(self.numbers)  # zwraca wynik z metody

    def mean(self):  # definiuje metode nalezaca do klasy
        return sum(self.numbers) / len(self.numbers)  # zwraca wynik z metody

    def median(self):  # definiuje metode nalezaca do klasy
        sorted_nums = sorted(self.numbers)  # przechowuje posortowana liste
        n = len(sorted_nums)  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        if n % 2 == 1:  # sprawdza warunek
            return sum(self.numbers) / len(self.numbers)  # zwraca wynik z metody

    def median(self):  # definiuje metode nalezaca do klasy
        sorted_nums = sorted(self.numbers)  # przechowuje posortowana liste
        n = len(sorted_nums)  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        if n % 2 == 1:  # sprawdza warunek
            return sorted_nums[n // 2]  # zwraca wynik z metody
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            return (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2  # zwraca wynik z metody

    def show_statistics(self):  # definiuje metode nalezaca do klasy
        print('Maximum:', self.maximum())  # wyswietla tekst lub wartosci w konsoli
        print('Minimum:', self.minimum())  # wyswietla tekst lub wartosci w konsoli
        print('Mean:', self.mean())  # wyswietla tekst lub wartosci w konsoli
        print('Median:', self.median())  # wyswietla tekst lub wartosci w konsoli
