# Zadanie 2.3. Ustalamy, których uczniów zabrakło na zajęciach.

all_students = {'Alice', 'John', 'Sara', 'Bob'}  # Zapisuje zbiór wszystkich uczniów.
attended_students = {'Alice', 'Bob'}  # Zapisuje zbiór obecnych na zajęciach.
absent_students = all_students - attended_students  # Odejmowanie zbiorów zostawia tych uczniów, których nie ma wśród obecnych.
print(sorted(absent_students))  # Wyświetla imiona nieobecnych w kolejności alfabetycznej.
