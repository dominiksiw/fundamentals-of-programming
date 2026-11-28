# Zadanie 5.4. Zliczanie godzin zajęć w semestrze zimowym.

winter_semester = {  # Łączy nazwy przedmiotów z przydzielonymi godzinami.
    "math": 60,  # Zapisuje liczbę godzin matematyki.
    "programming": 30,  # Zapisuje liczbę godzin programowania.
    "history": 15,  # Zapisuje liczbę godzin historii.
}  # Kończy definicję słownika przedmiotów.

total_hours = sum(winter_semester.values())  # Dodaje wszystkie wartości słownika i otrzymuje 105.
print(f"The total number of hours in the winter semester is {total_hours}.")  # Wypisuje łączną liczbę godzin.
