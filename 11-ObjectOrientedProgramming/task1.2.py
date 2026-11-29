###
# Square class with area and perimeter methods
#
class Square:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, a):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.a = a  # ustawia lub korzysta z atrybutu obiektu
    def area(self):  # definiuje metode nalezaca do klasy
        return self.a * self.a  # zwraca wynik z metody
    def perimeter(self):            # nowa metoda  # definiuje metode nalezaca do klasy
        return self.a * 4  # zwraca wynik z metody

square1 = Square(4)  # wywoluje metode lub korzysta z obiektu
square2 = Square(6)  # wywoluje metode lub korzysta z obiektu

print('Square with side 4:')  # wyswietla tekst lub wartosci w konsoli
print(f'Area is {square1.area()}, Perimeter is {square1.perimeter()}.')  # wyswietla tekst lub wartosci w konsoli
print('Square with side 6:')  # wyswietla tekst lub wartosci w konsoli
print(f'Area is {square2.area()}, Perimeter is {square2.perimeter()}.')  # wyswietla tekst lub wartosci w konsoli
