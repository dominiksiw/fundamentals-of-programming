from contact import Contact  # importuje klase lub funkcje z innego pliku
from contact_list import ContactList  # importuje klase lub funkcje z innego pliku

contact_list = ContactList()  # wywoluje metode lub korzysta z obiektu
contact_list.add_contact(Contact("John Brown", "brown@onet.pl", "555234000"))  # wywoluje metode lub korzysta z obiektu
contact_list.add_contact(Contact("Anna May", "am@o2.pl", "232000199"))  # wywoluje metode lub korzysta z obiektu
contact_list.add_contact(Contact("George Small", "smallg@google.pl", "222999100"))  # wywoluje metode lub korzysta z obiektu
contact_list.add_contact(Contact("Paola Big", "bigpaola@poczta.pl", "100200300"))  # wywoluje metode lub korzysta z obiektu

contact_list.show_contacts()  # wywoluje metode lub korzysta z obiektu
