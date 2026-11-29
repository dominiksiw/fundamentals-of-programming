from stadium_c import C  # importuje klase lub funkcje z innego pliku

stadium = C({"A":120, "D":150, "G":90, "K":110})  # wywoluje metode lub korzysta z obiektu
stadium.m1("G", 130)  # wywoluje metode lub korzysta z obiektu
print(stadium.m2("GD"))    # 280  # wyswietla tekst lub wartosci w konsoli
print(stadium.m2("KEJ"))   # 110  # wyswietla tekst lub wartosci w konsoli
