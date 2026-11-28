# Zadanie 5.22. Wczytujemy dane produktu i zapisujemy je w pliku product.json.

import json  # Udostępnia zapis słownika w formacie JSON.
import math  # Udostępnia sprawdzanie, czy cena jest skończoną liczbą.
from pathlib import Path  # Udostępnia tworzenie ścieżki pliku wynikowego.


def read_price():  # Wczytuje cenę produktu i zaokrągla ją do dwóch miejsc po przecinku.
    while True:  # Ponawia pytanie, dopóki użytkownik nie poda poprawnej ceny.
        text = input('Price: ').strip().replace(',', '.')  # Dopuszcza przecinek albo kropkę jako separator dziesiętny.
        try:  # Obejmuje instrukcję zamiany tekstu na liczbę.
            price = float(text)  # Zamienia podaną wartość na liczbę zmiennoprzecinkową.
        except ValueError:  # Obsługuje odpowiedź, której nie da się odczytać jako liczby.
            print('Enter a valid price.')  # Informuje, że trzeba wpisać liczbę.
            continue  # Wraca do pytania o cenę.
        if math.isfinite(price) and price >= 0:  # Akceptuje skończone, nieujemne wartości.
            return round(price, 2)  # Zwraca liczbę typu float z dokładnością do dwóch miejsc po przecinku.
        print('Enter a nonnegative finite price.')  # Prosi o zwykłą, nieujemną kwotę.


def read_paid():  # Wczytuje odpowiedź o opłaceniu produktu.
    while True:  # Ponawia pytanie do czasu rozpoznania odpowiedzi.
        answer = input('Paid (yes/no): ').strip().lower()  # Odczytuje odpowiedź i ujednolica wielkość liter.
        if answer in ('yes', 'y', 'tak'):  # Rozpoznaje odpowiedź twierdzącą.
            return True  # Zwraca wartość logiczną prawda.
        if answer in ('no', 'n', 'nie'):  # Rozpoznaje odpowiedź przeczącą.
            return False  # Zwraca wartość logiczną fałsz.
        print('Enter yes or no.')  # Wyświetla komunikat po nierozpoznanej odpowiedzi.


if __name__ == '__main__':  # Pobiera dane przy bezpośrednim uruchomieniu skryptu.
    name = input('Product name: ').strip()  # Odczytuje nazwę produktu jako tekst.
    product = {'name': name, 'price': read_price(), 'paid': read_paid()}  # Łączy tekst, liczbę i wartość logiczną w słownik.
    output_file = Path(__file__).resolve().with_name('product.json')  # Wskazuje plik wynikowy obok skryptu.
    with output_file.open('w', encoding='utf-8') as file:  # Przygotowuje plik do zapisu w kodowaniu UTF-8.
        json.dump(product, file, ensure_ascii=False, indent=4)  # Zapisuje cenę jako liczbę, a status jako true lub false.
        file.write('\n')  # Dodaje końcowy znak nowej linii.
    print('Data has been written to', output_file.name)  # Potwierdza zapis danych produktu.
