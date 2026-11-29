from statistics_class import Statistics  # importuje klase lub funkcje z innego pliku

stats = Statistics()  # wywoluje metode lub korzysta z obiektu
for n in [12, 37, 6, 9, 17]:  # rozpoczyna petle przechodzaca po elementach
    stats.add_number(n)  # wywoluje metode lub korzysta z obiektu

stats.show_numbers()  # wywoluje metode lub korzysta z obiektu
stats.show_statistics()  # wywoluje metode lub korzysta z obiektu
