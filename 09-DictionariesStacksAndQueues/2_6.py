# Zadanie 2.6. Sprawdzamy komplet wymaganych uprawnień na przykładowych zbiorach.

required_permissions = {'read', 'write', 'execute'}  # Zapisuje trzy uprawnienia wymagane do wykonania czynności.
user_permissions = {'read', 'write'}  # Zapisuje dwa uprawnienia posiadane przez użytkownika.
has_permissions = required_permissions.issubset(user_permissions)  # Sprawdza, czy wszystkie wymagane uprawnienia należą do zbioru użytkownika.
print(has_permissions)  # Wypisuje False, ponieważ użytkownikowi brakuje uprawnienia execute.
