class C:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, first_name, last_name, age, seniority):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.first_name = first_name  # ustawia lub korzysta z atrybutu obiektu
        self.last_name = last_name  # ustawia lub korzysta z atrybutu obiektu
        self.age = age  # ustawia lub korzysta z atrybutu obiektu
        self.seniority = seniority  # ustawia lub korzysta z atrybutu obiektu

    def __str__(self):  # definiuje metode nalezaca do klasy
        result = f"{self.last_name}{self.first_name[0]}{self.seniority}"  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        if self.age >= 18:  # sprawdza warunek
            return result.upper()  # zwraca wynik z metody
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            return result.lower()  # zwraca wynik z metody
