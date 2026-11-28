# Zadanie 5.15. Pokazujemy, jak Python zamienia słownik na tekst w formacie JSON.

import json  # Wczytuje standardowy moduł do odczytu i zapisu JSON.

data = {'city': 'Kraków', 'visited': True, 'years': [2024, 2025]}  # Tworzy słownik z tekstem, wartością logiczną i listą.
json_text = json.dumps(data, ensure_ascii=False, indent=4)  # Zamienia dane na tekst JSON z polskimi literami i wcięciami.
print(json_text)  # Wypisuje JSON, w którym Pythonowe True jest zapisane jako true.
