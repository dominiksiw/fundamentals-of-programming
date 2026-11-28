# Zadanie 2.5. Dopisujemy kolejne produkty do listy zakupów aż do wpisania 0.

from pathlib import Path  # Wczytuje klasę do tworzenia ścieżek do plików.


def add_product(file_name, product_name):  # Przyjmuje ścieżkę listy zakupów i nazwę kolejnego produktu.
    with open(file_name, 'a', encoding='utf-8') as file:  # Otwiera plik w trybie dopisywania i zachowuje poprzednie wpisy.
        file.write(product_name + '\n')  # Dopisuje produkt i kończy jego wiersz.


if __name__ == '__main__':  # Wczytuje produkty przy bezpośrednim uruchomieniu pliku.
    shopping_list = Path(__file__).resolve().with_name('shopping_list.txt')  # Wskazuje listę zakupów obok skryptu.
    while True:  # Powtarza pytanie o kolejny produkt, dopóki nie wykona instrukcji break.
        product = input('Enter product name (0 stops): ')  # Wczytuje nazwę produktu jako tekst.
        if product == '0':  # Rozpoznaje znak kończący wczytywanie listy.
            break  # Kończy pętlę przed zapisaniem znaku 0.
        add_product(shopping_list, product)  # Dopisuje podany produkt do pliku.
