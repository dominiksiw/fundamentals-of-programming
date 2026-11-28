# Zadanie 2.5. Łączymy dwa zbiory kontaktów bez powtarzania adresów.

contacts_a = {'john@example.com', 'alice@example.com', 'bob@example.com'}  # Zapisuje kontakty z pierwszej listy.
contacts_b = {'bob@example.com', 'michael@example.com', 'sara@example.com'}  # Zapisuje kontakty z drugiej listy, w tym wspólny adres Boba.
merged_contacts = contacts_a | contacts_b  # Oblicza sumę zbiorów, więc wspólny adres pojawia się tylko raz.
print('Merged contacts:', sorted(merged_contacts))  # Wypisuje wszystkie połączone kontakty w kolejności alfabetycznej.
