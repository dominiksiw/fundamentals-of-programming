class C:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, sectors):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.sectors = sectors  # ustawia lub korzysta z atrybutu obiektu

    def m1(self, s, n):  # definiuje metode nalezaca do klasy
        self.sectors[s] = n  # ustawia lub korzysta z atrybutu obiektu

    def m2(self, s):  # definiuje metode nalezaca do klasy
        total = 0  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        for letter in s:  # rozpoczyna petle przechodzaca po elementach
            if letter in self.sectors:  # sprawdza warunek
                total += self.sectors[letter]  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        return total  # zwraca wynik z metody
