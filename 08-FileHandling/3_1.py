# Zadanie 3.1. Pokazujemy, jak wyrażenie regularne odnajduje wzorzec w tekście.

import re  # Wczytuje moduł Pythona do obsługi wyrażeń regularnych.

text = 'Zamówienie 120 ma kod odbioru 54.'  # Zapisuje przykładowy tekst z dwiema liczbami.
pattern = r'\d+'  # Wzorzec \d oznacza cyfrę, a plus pozwala dopasować jedną cyfrę lub więcej.
matches = re.findall(pattern, text)  # Zwraca listę wszystkich dopasowanych fragmentów tekstu.
print(matches)  # Wypisuje znalezione fragmenty jako napisy: ['120', '54'].
