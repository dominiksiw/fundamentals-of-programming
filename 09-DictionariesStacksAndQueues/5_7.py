# Zadanie 5.7. Zestawienie średnich cen pokojów w Krakowie i Sopocie.

def hotel_list(hotels):  # Przyjmuje listę słowników opisujących hotele.
    names = []  # Przygotowuje pustą listę nazw.
    for hotel in hotels:  # Przegląda kolejno dane wszystkich hoteli.
        names.append(hotel["name"])  # Dodaje nazwę bieżącego hotelu do listy.
    return ",".join(names)  # Łączy nazwy w jeden napis rozdzielony przecinkami.

def avg_price(hotels):  # Przyjmuje listę hoteli i zwraca zaokrągloną średnią cenę.
    total = 0  # Ustawia początkową sumę cen pokojów.
    for hotel in hotels:  # Przechodzi przez listę słowników.
        total += hotel["price"]  # Dodaje do sumy cenę pokoju z kolejnego hotelu.
    return round(total / len(hotels))  # Dzieli sumę przez liczbę hoteli i zaokrągla wynik do liczby całkowitej.

if __name__ == "__main__":  # Wypisuje zestawienie po bezpośrednim uruchomieniu pliku.
    hotels_in_krakow = [  # Zbiera nazwy i ceny czterech hoteli w Krakowie.
        {"name": "Sky", "price": 320.00},  # Zapisuje dane hotelu Sky.
        {"name": "Metropol", "price": 480.00},  # Zapisuje dane hotelu Metropol.
        {"name": "New Port", "price": 420.00},  # Zapisuje dane hotelu New Port.
        {"name": "Aparthotel", "price": 390.00},  # Zapisuje dane hotelu Aparthotel.
    ]  # Kończy listę hoteli krakowskich.
    hotels_in_sopot = [  # Zbiera nazwy i ceny czterech hoteli w Sopocie.
        {"name": "Focus", "price": 510.00},  # Zapisuje dane hotelu Focus.
        {"name": "Aqua", "price": 345.00},  # Zapisuje dane hotelu Aqua.
        {"name": "La Boutique", "price": 390.00},  # Zapisuje dane hotelu La Boutique.
        {"name": "Marina", "price": 410.00},  # Zapisuje dane hotelu Marina.
    ]  # Kończy listę hoteli sopockich.

    krakow_price = avg_price(hotels_in_krakow)  # Oblicza zaokrągloną średnią cenę w Krakowie.
    sopot_price = avg_price(hotels_in_sopot)  # Oblicza zaokrągloną średnią cenę w Sopocie.
    print(f"Hotels in Krakow: {hotel_list(hotels_in_krakow)}")  # Wyświetla nazwy hoteli w Krakowie.
    print(f"Average hotel price in Krakow: {krakow_price}")  # Wyświetla średnią cenę w Krakowie.
    print(f"Hotels in Sopot: {hotel_list(hotels_in_sopot)}")  # Wyświetla nazwy hoteli w Sopocie.
    print(f"Average hotel price in Sopot: {sopot_price}")  # Wyświetla średnią cenę w Sopocie.
    if krakow_price < sopot_price:  # Sprawdza, czy krakowska średnia jest niższa.
        print("Cheaper hotels in: Krakow")  # Wskazuje Kraków jako tańsze miasto.
    elif sopot_price < krakow_price:  # Sprawdza, czy sopocka średnia jest niższa.
        print("Cheaper hotels in: Sopot")  # Wskazuje Sopot jako tańsze miasto.
    else:  # Obsługuje równe zaokrąglone średnie.
        print("The rounded average prices are equal.")  # Informuje o jednakowych wynikach po zaokrągleniu.
