# Zadanie 5.3. Tłumaczenie pojedynczego angielskiego słowa na polski.

translations = {  # Tworzy słownik, w którym klucze są po angielsku, a wartości po polsku.
    "computer": "komputer",  # Zapisuje tłumaczenie słowa computer.
    "mouse": "myszka",  # Zapisuje tłumaczenie słowa mouse.
    "keyboard": "klawiatura",  # Zapisuje tłumaczenie słowa keyboard.
    "printer": "drukarka",  # Zapisuje tłumaczenie słowa printer.
}  # Kończy definicję słownika tłumaczeń.

word = input("Enter an English word: ").strip().lower()  # Wczytuje słowo, usuwa skrajne spacje i zamienia litery na małe.
translation = translations.get(word)  # Pobiera tłumaczenie lub None, jeśli klucza nie ma.
if translation is None:  # Sprawdza, czy brakuje tłumaczenia.
    print("Translation unavailable.")  # Informuje, że słowa nie znaleziono.
else:  # Obsługuje przypadek, w którym tłumaczenie istnieje.
    print(f"Polish translation: {translation}")  # Wypisuje polski odpowiednik słowa.
