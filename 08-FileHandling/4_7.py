# Zadanie 4.7. Liczymy samogłoski angielskie za pomocą wyrażenia regularnego.

import re  # Wczytuje moduł do pracy z wyrażeniami regularnymi.

text = input("Enter text: ")  # Pobiera tekst wpisany przez użytkownika.
vowels = re.findall(r"[aeiouAEIOU]", text)  # Zbiera każde wystąpienie małej lub wielkiej samogłoski.
vowel_count = len(vowels)  # Liczy elementy listy dopasowań.
print(f"Number of vowels: {vowel_count}")  # Wypisuje obliczoną liczbę samogłosek.
