# Zadanie 1.3. Opisujemy przykładowy telefon sześcioma parami klucz i wartość.

mobile = {  # Tworzy słownik z informacjami o telefonie.
    'OS': 'Android',  # Podaje nazwę systemu operacyjnego.
    'Brand': 'Samsung',  # Podaje producenta urządzenia.
    'Model': 'Galaxy A55',  # Podaje nazwę modelu.
    'Storage (GB)': 128,  # Zapisuje pojemność pamięci na pliki w gigabajtach.
    'RAM (GB)': 8,  # Zapisuje ilość pamięci operacyjnej w gigabajtach.
    'Color': 'Black',  # Podaje kolor obudowy.
}  # Kończy opis telefonu.
for key, value in mobile.items():  # Pobiera kolejno klucz i odpowiadającą mu wartość.
    print(f'{key} : {value}')  # Wyświetla obie części pary w jednym wierszu.
