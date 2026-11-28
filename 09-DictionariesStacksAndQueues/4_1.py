# Zadanie 4.1. Pokazujemy działanie kolejki na przykładzie kolejki osób.
# FIFO oznacza, że pierwsza dodana osoba zostaje obsłużona jako pierwsza.
# Przykład odpowiada działaniu skryptu queue_example.py z rozdziału.

from queue import Queue  # Importuje klasę kolejki działającej w kolejności FIFO.

people = Queue()  # Tworzy pustą kolejkę osób.
people.put('Michael')  # Dodaje Michaela jako pierwszą osobę.
people.put('Charlotte')  # Dodaje Charlotte za Michaelem.
people.put('Olivia')  # Dodaje Olivię na końcu kolejki.
print('Number of queue elements:', people.qsize())  # Wypisuje liczbę oczekujących osób.

while not people.empty():  # Powtarza obsługę, dopóki ktoś czeka w kolejce.
    person = people.get()  # Pobiera następną osobę z początku kolejki.
    print(person)  # Wypisuje imię obsługiwanej osoby.
