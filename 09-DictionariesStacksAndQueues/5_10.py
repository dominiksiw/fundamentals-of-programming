# Zadanie 5.10. Materiał wideo o plikach JSON i krótki przykład odczytu danych.
# Film z polecenia: https://youtu.be/pTT7HMqDnJw?feature=shared
# Zwróć uwagę na różnicę między json.load() dla pliku i json.loads() dla napisu.

import json  # Wczytuje narzędzia Pythona do pracy z formatem JSON.

text = '{"name": "Ola", "votes": 2}'  # Zapisuje przykładowy obiekt JSON jako napis.
result = json.loads(text)  # Zamienia napis JSON na słownik Pythona.
print(result["votes"])  # Pobiera i wypisuje liczbę głosów spod klucza votes.
