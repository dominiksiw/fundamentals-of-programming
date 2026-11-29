class ContactList:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.contacts = []  # ustawia lub korzysta z atrybutu obiektu

    def add_contact(self, contact):  # definiuje metode nalezaca do klasy
        self.contacts.append(contact)  # ustawia lub korzysta z atrybutu obiektu

    def show_contacts(self):  # definiuje metode nalezaca do klasy
        for contact in self.contacts:  # rozpoczyna petle przechodzaca po elementach
            print(contact.name, contact.email, contact.telephone)  # wyswietla tekst lub wartosci w konsoli
