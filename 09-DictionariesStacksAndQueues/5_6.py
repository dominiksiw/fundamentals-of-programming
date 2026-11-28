# Zadanie 5.6. Tworzenie jednego słownika z dwóch zestawów danych.

basic_data = {  # Zawiera dane podstawowe przykładowej osoby.
    "name": "Barbara",  # Łączy klucz name z imieniem.
    "age": 21,  # Łączy klucz age z wiekiem.
}  # Kończy definicję danych podstawowych.
advanced_data = {  # Zawiera dodatkowe dane tej osoby.
    "status": "student",  # Zapisuje status osoby.
    "married": False,  # Zapisuje wartość logiczną określającą stan cywilny.
    "interest": ["reading", "swimming"],  # Zapisuje zainteresowania w postaci listy.
}  # Kończy definicję danych dodatkowych.

person = basic_data.copy()  # Tworzy nowy słownik na podstawie danych podstawowych.
person.update(advanced_data)  # Dodaje do niego trzy klucze z danymi dodatkowymi.
print(person)  # Wypisuje utworzony słownik zawierający pięć par klucz i wartość.
