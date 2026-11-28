# Zadanie 5.5. Słownik częstości słów w akapicie.
# Dokumentacja split(): https://docs.python.org/3/library/stdtypes.html#str.split

from string import punctuation  # Wczytuje zestaw podstawowych znaków interpunkcyjnych.

def count_words(paragraph):  # Przyjmuje tekst i zwraca zliczenia poszczególnych słów.
    counts = {}  # Tworzy pusty słownik liczników.
    for token in paragraph.lower().split():  # Zamienia litery na małe i dzieli tekst na fragmenty oddzielone białymi znakami.
        word = token.strip(punctuation)  # Usuwa znaki interpunkcyjne z początku i końca fragmentu.
        if word:  # Pomija pusty fragment powstały na przykład z samej interpunkcji.
            counts[word] = counts.get(word, 0) + 1  # Zwiększa licznik, przyjmując zero dla nowego słowa.
    return counts  # Zwraca słownik zawierający słowa i liczby wystąpień.

if __name__ == "__main__":  # Uruchamia pokaz po bezpośrednim uruchomieniu pliku.
    paragraph = "cat dog mouse cat rat cat mouse"  # Zapisuje akapit z polecenia.
    for word, count in count_words(paragraph).items():  # Pobiera kolejno każde słowo i jego licznik.
        print(f"{word}: {count}")  # Wypisuje słowo i liczbę jego wystąpień.
