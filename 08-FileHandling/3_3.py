# Zadanie 3.3. Szukamy dat, telefonów, liczb i imion w tekście z polecenia.
# Wzorce można też wkleić do https://regex101.com/ i wybrać składnię Python.

import re  # Wczytuje narzędzia do wyszukiwania tekstu za pomocą wzorców.

text = (  # Składa podane zdania w jeden napis.
    'Alice was born on March 12, 1992. Her brother, John, was born on June 5, 1988. '  # Dodaje dwie pełne daty i dwa imiona.
    'They have a mutual friend named Mike, whose phone number is 555-123-4567. '  # Dodaje trzecie imię i pierwszy telefon.
    'In their hometown, which has a population of 1,234 or 1,235 people, '  # Dodaje dwie liczby z separatorami tysięcy.
    'a holiday festival is held every year on December 25. '  # Dodaje dzień i miesiąc bez roku.
    'Alice works in an office with 30 employees. Her phone number is 555-765-4321.'  # Dodaje liczbę pracowników i drugi telefon.
)  # Zamyka napis z tekstem przykładowym.

months = (  # Zbiera nazwy miesięcy do użycia w wyrażeniu regularnym.
    'January|February|March|April|May|June|July|August|'  # Wymienia miesiące od stycznia do sierpnia.
    'September|October|November|December'  # Dodaje pozostałe cztery miesiące.
)  # Zamyka napis. Znak | oznacza wybór jednej z nazw.

patterns = {  # Przypisuje osobny wzorzec do każdego rodzaju szukanego fragmentu.
    'Dates': rf'\b(?:{months}) \d{{1,2}}, \d{{4}}\b',  # Wymaga miesiąca, dnia, przecinka i czterocyfrowego roku.
    'Phone numbers': r'\b\d{3}-\d{3}-\d{4}\b',  # Szuka trzech grup cyfr rozdzielonych myślnikami.
    'Numbers with thousands separators': r'\b\d{1,3}(?:,\d{3})+\b',  # Szuka grup po trzy cyfry po każdym przecinku.
    'Names': r'\b(?:Alice|John|Mike)\b',  # Wybiera imiona występujące w przykładzie, pomijając inne słowa z wielką literą.
    'Whole numbers': r'(?<![\w-])(?<!\d,)\d+\b(?!-|,\d)',  # Pomija fragmenty numerów telefonu i liczb z przecinkiem.
}  # Zamyka słownik etykiet i wzorców.

for label, pattern in patterns.items():  # Pobiera etykietę i wzorzec każdej kategorii.
    matches = re.findall(pattern, text)  # Zbiera wszystkie dopasowania dla bieżącego wzorca w kolejności wystąpienia.
    print(f'{label}: {matches}')  # Wypisuje kategorię oraz znalezione fragmenty.
