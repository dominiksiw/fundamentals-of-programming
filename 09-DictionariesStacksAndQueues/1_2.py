# Zadanie 1.2. Ćwiczymy odczyt, zmianę i przeglądanie słowników.

student = {  # Tworzy słownik reprezentujący studenta.
    'name': 'John',  # Zapisuje imię pod kluczem name.
    'age': 22,  # Zapisuje wiek jako liczbę całkowitą.
    'major': 'Computer Science',  # Zapisuje nazwę kierunku.
}  # Kończy definicję słownika.
print(student['name'])  # Wyświetla imię odczytane pod kluczem name.
student['grade'] = 'A'  # Dodaje nowy klucz grade wraz z oceną.
student['age'] = 23  # Zastępuje poprzednią wartość zapisaną pod kluczem age.
del student['major']  # Usuwa parę z kluczem major i zapisaną pod nim wartością.
print(student)  # Wyświetla słownik po wszystkich zmianach.

fruits = {'apple': 3, 'banana': 5, 'orange': 2}  # Przypisuje liczbę sztuk do nazwy każdego owocu.
for fruit in fruits:  # Pobiera z iterowanego słownika kolejne klucze, czyli nazwy owoców.
    print(fruit)  # Wypisuje nazwę bieżącego owocu.
for count in fruits.values():  # Dzięki values() pobiera same wartości, czyli liczby sztuk.
    print(count)  # Wypisuje bieżącą liczbę sztuk.
for fruit, count in fruits.items():  # Dzięki items() rozpakowuje każdą parę jako nazwę i liczbę sztuk.
    print(f'The count of {fruit} is {count}')  # Pokazuje nazwę owocu razem z liczbą sztuk.

person = {'name': 'Alice', 'age': 30}  # Tworzy słownik z danymi drugiej osoby.
if 'name' in person:  # Sprawdza, czy w słowniku istnieje klucz name.
    print('Name is present in the dictionary.')  # Informuje, że klucz istnieje.
else:  # Wybiera tę gałąź, gdy klucza brakuje.
    print('Name is not present.')  # Informuje o braku klucza.
