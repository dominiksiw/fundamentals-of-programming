# Moduł do zadania 4.5. Odczytujemy wybrane pola z nagłówka i treść surowej wiadomości.

import re  # Udostępnia wyrażenia regularne do oddzielenia i odczytu fragmentów wiadomości.

def _email_parts(raw_email):  # Przyjmuje całą wiadomość w postaci napisu.
    return re.split(r'\r?\n[ \t]*\r?\n', raw_email, maxsplit=1)  # Dzieli ją na nagłówek i treść przy pierwszym pustym wierszu.


def _header_value(raw_email, field):  # Przyjmuje wiadomość i nazwę pola nagłówka.
    header = _email_parts(raw_email)[0]  # Pobiera część przed treścią wiadomości.
    pattern = rf'^{re.escape(field)}:[ \t]*([^\r\n]*(?:\r?\n[ \t]+[^\r\n]*)*)'  # Wyszukuje pole i wcięte wiersze jego kontynuacji.
    match = re.search(pattern, header, flags=re.IGNORECASE | re.MULTILINE)  # Sprawdza początki wierszy bez rozróżniania wielkości liter.
    if match is None:  # Rozpoznaje brak szukanego pola w nagłówku.
        return ''  # Zwraca pusty napis, gdy pole nie występuje.
    return re.sub(r'\r?\n[ \t]+', ' ', match.group(1)).strip()  # Łączy linie pola w jeden napis i usuwa skrajne odstępy.


def _address(value):  # Przyjmuje treść pola From albo To.
    match = re.search(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', value)  # Wybiera pierwszy adres w postaci nazwa@domena.
    return match.group(0) if match else ''  # Zwraca cały dopasowany adres albo pusty napis.


def email_sender(raw_email):  # Przyjmuje pełną wiadomość do odczytania nadawcy.
    return _address(_header_value(raw_email, 'From'))  # Wyciąga adres z pola From.


def email_recipient(raw_email):  # Przyjmuje pełną wiadomość do odczytania odbiorcy.
    return _address(_header_value(raw_email, 'To'))  # Wyciąga adres z pola To.


def email_subject(raw_email):  # Przyjmuje pełną wiadomość do odczytania tematu.
    return _header_value(raw_email, 'Subject')  # Zwraca tekst pola Subject.


def email_body(raw_email):  # Przyjmuje pełną wiadomość do odczytania treści.
    parts = _email_parts(raw_email)  # Dzieli wiadomość na nagłówek i ewentualną treść.
    return parts[1] if len(parts) == 2 else ''  # Zwraca część po pustej linii, jeśli istnieje.
