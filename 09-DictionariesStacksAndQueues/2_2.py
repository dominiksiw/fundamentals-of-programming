# Zadanie 2.2. Usuwamy powtórzone adresy e-mail przez zamianę listy na zbiór.

emails = ['john@example.com', 'jane@example.com', 'john@example.com', 'alex@example.com']  # Zapisuje adresy z dwoma wystąpieniami adresu Johna.
unique_emails = set(emails)  # Tworzy zbiór, w którym każdy adres występuje tylko raz.
print(sorted(unique_emails))  # Wyświetla unikalne adresy w stałej kolejności alfabetycznej.
