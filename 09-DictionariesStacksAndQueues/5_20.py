# Zadanie 5.20. Zapisujemy przykładowe dane pacjenta z polecenia w pliku patient.json.

import json  # Udostępnia zapisywanie słowników w formacie JSON.
from pathlib import Path  # Ułatwia wskazanie pliku wynikowego obok skryptu.

data = {  # Tworzy słownik główny z przykładowym rekordem.
    'patient_record': {  # Wprowadza zagnieżdżony słownik danych pacjenta.
        'patient_id': 'P001234',  # Zapisuje identyfikator jako tekst.
        'first_name': 'John',  # Zapisuje imię z danych przykładowych.
        'last_name': 'Doe',  # Zapisuje nazwisko.
        'date_of_birth': '1985-05-15',  # Zapisuje datę urodzenia w formacie rok-miesiąc-dzień.
        'gender': 'Male',  # Zapisuje pole płci.
        'contact_info': {  # Rozpoczyna słownik danych kontaktowych.
            'phone_number': '+1-555-123-4567',  # Zapisuje numer telefonu jako tekst z prefiksem.
            'email': 'johndoe@example.com',  # Zapisuje adres e-mail z przykładu.
            'address': {  # Rozpoczyna słownik adresu.
                'street': '123 Main St',  # Zapisuje ulicę i numer domu.
                'city': 'New York',  # Zapisuje miasto.
                'state': 'NY',  # Zapisuje skrót stanu.
                'postal_code': '10001',  # Zapisuje kod pocztowy jako tekst.
                'country': 'USA',  # Zapisuje kraj.
            },  # Kończy dane adresowe.
        },  # Kończy dane kontaktowe.
        'medical_history': {  # Rozpoczyna słownik z przykładową historią chorób.
            'allergies': ['Penicillin', 'Peanuts'],  # Zapisuje alergie na liście.
            'current_medications': ['Lisinopril 10mg', 'Metformin 500mg'],  # Zapisuje leki z przykładu na liście.
            'past_illnesses': ['Hypertension', 'Type 2 Diabetes'],  # Zapisuje choroby z przykładu na liście.
            'surgeries': [  # Rozpoczyna listę zabiegów.
                {  # Otwiera słownik opisujący jeden zabieg.
                    'surgery_type': 'Appendectomy',  # Zapisuje rodzaj zabiegu.
                    'date': '2015-08-20',  # Zapisuje datę zabiegu.
                },  # Kończy opis zabiegu.
            ],  # Kończy listę zabiegów.
        },  # Kończy historię chorób.
    },  # Kończy rekord pacjenta.
}  # Kończy słownik główny.

output_file = Path(__file__).resolve().with_name('patient.json')  # Wskazuje plik wynikowy w folderze skryptu.
with output_file.open('w', encoding='utf-8') as file:  # Tworzy plik lub zastępuje jego poprzednią zawartość.
    json.dump(data, file, ensure_ascii=False, indent=4)  # Zapisuje cały słownik jako JSON z czterema spacjami wcięcia.
    file.write('\n')  # Kończy plik znakiem nowej linii.
print('Data has been written to', output_file.name)  # Potwierdza zapis i podaje nazwę pliku.
