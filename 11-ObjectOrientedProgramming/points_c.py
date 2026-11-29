class C:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, points):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.points = points  # ustawia lub korzysta z atrybutu obiektu

    def m(self, n):  # definiuje metode nalezaca do klasy
        count = 0  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        for point in self.points:  # rozpoczyna petle przechodzaca po elementach
            x = point[0]  # przypisuje wartosc do zmiennej
            y = point[1]  # przypisuje wartosc do zmiennej
            if x > 0 and y > 0:  # sprawdza warunek
                count += 1  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        return count >= n  # zwraca wynik z metody
