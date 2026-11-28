# Zadanie 4.5. Wypisujemy nadawcę, odbiorcę, temat i treść wiadomości e-mail.

from pathlib import Path  # Udostępnia budowanie ścieżki do pliku z wiadomością.
import emails  # Wczytuje funkcje z sąsiedniego pliku emails.py.

if __name__ == '__main__':  # Czyta i wypisuje wiadomość po bezpośrednim uruchomieniu pliku.
    chapter_folder = Path(__file__).resolve().parent.parent  # Przechodzi do folderu zawierającego dane rozdziału.
    email_file = chapter_folder / 'email.txt'  # Wskazuje plik zawierający surową wiadomość.
    raw_email = email_file.read_text(encoding='utf-8')  # Odczytuje cały plik jako tekst.
    print('Sender:', emails.email_sender(raw_email))  # Wypisuje sam adres nadawcy.
    print('Recipient:', emails.email_recipient(raw_email))  # Wypisuje sam adres odbiorcy.
    print('Subject:', emails.email_subject(raw_email))  # Wypisuje temat wiadomości.
    print('Body:')  # Wyświetla podpis przed treścią wiadomości.
    print(emails.email_body(raw_email), end='')  # Wypisuje treść z zachowaniem przejść do nowej linii w pliku.
