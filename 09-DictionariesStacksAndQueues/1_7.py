# Zadanie 1.7. Wyświetlamy stan magazynu i liczymy wszystkie dostępne sztuki.

stock = {  # Tworzy słownik z nazwami produktów i ich ilościami.
    'Laptop': 15,  # Zapisuje liczbę laptopów.
    'Desktop PC': 10,  # Zapisuje liczbę komputerów stacjonarnych.
    'Monitor': 25,  # Zapisuje liczbę monitorów.
    'Keyboard': 50,  # Zapisuje liczbę klawiatur.
    'Mouse': 60,  # Zapisuje liczbę myszy.
    'External Hard Drive': 30,  # Zapisuje liczbę zewnętrznych dysków twardych.
    'Printer': 12,  # Zapisuje liczbę drukarek.
    'Router': 20,  # Zapisuje liczbę routerów.
    'USB Flash Drive': 100,  # Zapisuje liczbę pamięci USB.
    'Graphics Card': 8,  # Zapisuje liczbę kart graficznych.
}  # Kończy słownik stanu magazynu.

for product, quantity in stock.items():  # Pobiera z każdej pary nazwę produktu i liczbę sztuk.
    print(f'{product}: {quantity}')  # Wyświetla pozycję magazynową w jednym wierszu.
total_quantity = sum(stock.values())  # Sumuje liczby sztuk zapisane jako wartości słownika.
print(f'Total products: {total_quantity}')  # Wyświetla łączną liczbę wszystkich sztuk.
