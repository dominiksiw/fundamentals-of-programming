# Zadanie 1.4. Odczytujemy i zmieniamy dane osoby, także w zagnieżdżonej liście i słowniku.

person = {  # Tworzy słownik z sześcioma parami klucz i wartość.
    'name': 'Marek',  # Przechowuje imię jako napis typu str.
    'surname': 'Banach',  # Przechowuje nazwisko jako napis typu str.
    'age': 25,  # Przechowuje wiek jako liczbę całkowitą typu int.
    'hobby': ['swimming', 'excursions'],  # Przechowuje zainteresowania jako listę napisów.
    'married': True,  # Zapisuje stan cywilny jako wartość logiczną typu bool.
    'phone': {'landline': '123444321', 'mobile': '777888999'},  # Przechowuje numery jako napisy w zagnieżdżonym słowniku.
}  # Kończy słownik danych osoby.

print(person['name'])  # Odczytuje i wyświetla imię.
print(person['hobby'])  # Odczytuje i wyświetla listę zainteresowań.
print(person)  # Pokazuje pełne dane przed zmianami.

person['surname'] = 'Nowak'  # Zastępuje dotychczasowe nazwisko.
person['married'] = not person['married']  # Odwraca wartość logiczną, zmieniając True na False.
person['gender'] = 'male'  # Dodaje nową parę opisującą płeć.
person['hobby'].append('bicycle')  # Dopisuje kolejne zainteresowanie na końcu istniejącej listy.
person['phone']['work'] = '313131444'  # Dodaje numer służbowy do zagnieżdżonego słownika telefonów.

for key, value in person.items():  # Przegląda pary ze słownika po wprowadzeniu zmian.
    print(f'{key}: {value}')  # Wyświetla nazwę pola i jego aktualną wartość w jednym wierszu.
