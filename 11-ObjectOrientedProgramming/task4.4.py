from ebook import EBook  # importuje klase lub funkcje z innego pliku

book = EBook("Dune", "Frank Herbert", 412)  # wywoluje metode lub korzysta z obiektu
book.open()  # wywoluje metode lub korzysta z obiektu
book.show_status()  # wywoluje metode lub korzysta z obiektu
book.next_page()  # wywoluje metode lub korzysta z obiektu
book.next_page()  # wywoluje metode lub korzysta z obiektu
book.show_status()  # wywoluje metode lub korzysta z obiektu
book.close()  # wywoluje metode lub korzysta z obiektu
book.next_page()    # nie powinno dzialac - ksiazka zamknieta  # wywoluje metode lub korzysta z obiektu
