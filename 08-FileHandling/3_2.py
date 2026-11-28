# Zadanie 3.2. Wzorce do 16 ćwiczeń i 8 zadań praktycznych z kursu RegexOne.
# Źródło ćwiczeń: https://regexone.com/
# Do pola na stronie wklejamy sam wypisany wzorzec, bez zapisu r'' z Pythona.

patterns = {  # Łączy oznaczenie każdego ćwiczenia z jego wzorcem.
    '1': r'^abc',  # Dopasowuje wspólny początek wszystkich podanych napisów.
    '1½': r'\d{3}',  # Szuka trzech kolejnych cyfr w dowolnym miejscu napisu.
    '2': r'^.{3}\.$',  # Dopasowuje trzy dowolne znaki i dosłowną kropkę na końcu.
    '3': r'^[cmf]an$',  # Dopuszcza na początku znaki c, m albo f, po których następuje an.
    '4': r'^[^b]og$',  # Dopasowuje og po pojedynczym znaku innym niż b.
    '5': r'^[A-C][n-p][a-c]$',  # Używa osobnego zakresu liter dla każdej z trzech pozycji.
    '6': r'^waz{3,5}up$',  # Dopuszcza od trzech do pięciu wystąpień litery z między wa i up.
    '7': r'^a{2,}b*c+$',  # Wymaga co najmniej dwóch liter a i jednej litery c, a b może się powtarzać lub nie wystąpić.
    '8': r'^\d+ files? found\?$',  # Dopasowuje liczbę, słowo file lub files oraz dosłowny znak zapytania na końcu.
    '9': r'^\d+\.\s+abc$',  # Wymaga białego znaku po numerze zakończonym kropką.
    '10': r'^Mission: successful$',  # Kotwice ^ i $ ograniczają dopasowanie do całego wiersza.
    '11': r'^(file[^.]+)\.pdf$',  # Przechwytuje nazwę pliku PDF rozpoczynającą się od file, bez rozszerzenia.
    '12': r'^([A-Z][a-z]{2} (\d{4}))$',  # Zewnętrzna grupa przechwytuje miesiąc z rokiem, a wewnętrzna tylko rok.
    '13': r'^(\d+)x(\d+)$',  # Zapisuje liczby po obu stronach litery x w osobnych grupach.
    '14': r'^I love (?:cats|dogs)$',  # Znak | pozwala wybrać jedno z dwóch zakończeń.
    '15': r'^.+$',  # Pokazuje dopasowanie całego niepustego wiersza, w tym cyfr i znaków specjalnych.
    'P1': r'^[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?$',  # Obsługuje znak, grupy tysięcy, ułamek i wykładnik.
    'P2': r'^(?:1[ -])?\(?(\d{3})\)?[ -]?\d{3}[ -]?\d{4}$',  # Przechwytuje trzycyfrowy numer kierunkowy.
    'P3': r'^([\w.-]+)(?:\+[\w.-]+)?@[\w.-]+$',  # Przechwytuje część adresu przed znakiem plus lub małpą.
    'P4': r'^<([A-Za-z][\w-]*)\b',  # Przechwytuje nazwę pierwszego znacznika HTML.
    'P5': r'^([\w-]+)\.(jpg|png|gif)$',  # Przechwytuje nazwę i rozszerzenie pliku graficznego w dwóch grupach.
    'P6': r'^\s*(\S(?:.*?\S)?)\s*$',  # Przechwytuje tekst od pierwszego do ostatniego znaku różnego od białego znaku.
    'P7': r'\b(\w+)\(([\w.]+):(\d+)\)',  # Przechwytuje nazwę metody, nazwę pliku i numer wiersza z komunikatu.
    'P8': r'^([A-Za-z][A-Za-z0-9+.-]*)://([^/:?#]+)(?::(\d+))?',  # Przechwytuje schemat adresu, host i opcjonalny port.
}  # Zamyka słownik wzorców.

if __name__ == '__main__':  # Wypisuje wzorce przy bezpośrednim uruchomieniu pliku.
    for exercise, pattern in patterns.items():  # Odczytuje kolejno oznaczenie ćwiczenia i pasujący do niego wzorzec.
        print(f'{exercise}: {pattern}')  # Pokazuje wzorzec gotowy do wklejenia w pole ćwiczenia.
