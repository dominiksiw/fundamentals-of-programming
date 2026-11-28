# Zadanie 5.8. Obliczanie łącznego kosztu koszyka.

prices = {"milk": 1.49, "butter": 2.09, "juice": 1.19, "bread": 1.99}  # Przypisuje każdemu produktowi jego cenę.
cart = {"juice": 3, "bread": 1, "milk": 2}  # Przypisuje wybranym produktom liczbę sztuk.

total = 0  # Ustawia początkowy koszt koszyka.
for product, quantity in cart.items():  # Pobiera nazwę produktu i zamówioną liczbę sztuk.
    total += prices[product] * quantity  # Mnoży cenę jednostkową przez ilość i dolicza wynik do sumy.

print(f"Total cost: {total:.2f}")  # Wypisuje obliczony koszt z dwiema cyframi po kropce.
