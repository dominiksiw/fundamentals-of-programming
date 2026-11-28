# Zadanie 1.5. Wyświetlamy pięć krajów z przykładowymi, zaokrąglonymi danymi o ludności.

countries = [  # Tworzy listę, której każdy element jest osobnym słownikiem.
    {'name': 'Poland', 'population': 38000000},  # Podaje Polskę i liczbę mieszkańców z przykładu.
    {'name': 'Germany', 'population': 83000000},  # Dodaje przykładowe dane dla Niemiec.
    {'name': 'France', 'population': 68000000},  # Dodaje przykładowe dane dla Francji.
    {'name': 'Spain', 'population': 48000000},  # Dodaje przykładowe dane dla Hiszpanii.
    {'name': 'Italy', 'population': 59000000},  # Dodaje przykładowe dane dla Włoch.
]  # Kończy listę krajów.

print(f"{'COUNTRY':<10} POPULATION")  # Wyświetla nagłówek z nazwą kraju wyrównaną do lewej w polu szerokości dziesięciu znaków.
for country in countries:  # Pobiera po jednym słowniku z listy krajów.
    print(f"{country['name']:<10} {country['population']}")  # Wypisuje nazwę i liczbę mieszkańców w osobnych kolumnach.
