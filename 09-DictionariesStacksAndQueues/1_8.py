# Zadanie 1.8. Porównujemy ceny i sumę cen przed obniżką o 10 procent i po niej.

def show_prices(prices, heading):  # Przyjmuje cennik i nagłówek do wyświetlenia.
    print(heading)  # Opisuje, czy wydruk pokazuje ceny przed obniżką, czy po niej.
    for product, price in prices.items():  # Odczytuje nazwy produktów razem z cenami.
        print(f'{product}: {price:.2f}')  # Wyświetla cenę z dokładnie dwiema cyframi po kropce.
    print(f'Total: {sum(prices.values()):.2f}')  # Dodaje wszystkie ceny z cennika i wyświetla sumę.


price_list = {  # Tworzy cennik odzieży na podstawie danych z zadania.
    'T-shirt': 19.99,  # Zapisuje cenę koszulki.
    'Jeans': 49.99,  # Zapisuje cenę dżinsów.
    'Jacket': 89.99,  # Zapisuje cenę kurtki.
    'Sneakers': 59.99,  # Zapisuje cenę butów.
    'Hat': 15.99,  # Zapisuje cenę nakrycia głowy.
}  # Kończy cennik.

show_prices(price_list, 'Prices before the discount')  # Wyświetla początkowy cennik i sumę pierwotnych cen.
for product in price_list:  # Przegląda kolejne klucze cennika, czyli nazwy produktów.
    price_list[product] = round(price_list[product] * 0.9, 2)  # Zachowuje 90 procent ceny i zaokrągla ją do dwóch miejsc.
show_prices(price_list, 'Prices after the 10% discount')  # Wyświetla zmieniony cennik i sumę obniżonych cen.
