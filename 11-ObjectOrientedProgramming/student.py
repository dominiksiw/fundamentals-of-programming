# class definition
class Student():  # definiuje klase, czyli wzorzec obiektu
    def __init__(self):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.name = ""  # ustawia lub korzysta z atrybutu obiektu
        self.age = 0  # ustawia lub korzysta z atrybutu obiektu
        self.major = ""  # ustawia lub korzysta z atrybutu obiektu
def main():  # definiuje metode nalezaca do klasy
    # object creation based on the class
    student1 = Student()  # wywoluje metode lub korzysta z obiektu
    student2 = Student()  # wywoluje metode lub korzysta z obiektu
    student3 = Student()  # wywoluje metode lub korzysta z obiektu
    student1.name = "Dominic"  # wywoluje metode lub korzysta z obiektu
    student1.age = 19  # wywoluje metode lub korzysta z obiektu
    student1.major = "Computer Science"  # wywoluje metode lub korzysta z obiektu
    student2.name = "Olivia"  # wywoluje metode lub korzysta z obiektu
    student2.age = 21  # wywoluje metode lub korzysta z obiektu
    student2.major = "Economics"  # wywoluje metode lub korzysta z obiektu
    student3.name = "Patric"  # wywoluje metode lub korzysta z obiektu
    student3.age = 23  # wywoluje metode lub korzysta z obiektu
    student3.major = "Economics"  # wywoluje metode lub korzysta z obiektu
    
    print('LIST OF STUDENTS')  # wyswietla tekst lub wartosci w konsoli
    print('================')  # wyswietla tekst lub wartosci w konsoli
    print(f'{student1.name}, {student1.age} years old, {student1.major}')  # wyswietla tekst lub wartosci w konsoli
    print(f'{student2.name}, {student2.age} years old, {student2.major}')  # wyswietla tekst lub wartosci w konsoli
    print(f'{student3.name}, {student3.age} years old, {student3.major}')  # wyswietla tekst lub wartosci w konsoli
if __name__ == "__main__":  # sprawdza, czy plik jest uruchamiany bezposrednio
    main()  # uruchamia glowna funkcje programu
