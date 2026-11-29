class SocialMediaProfile:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self, username):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.username = username  # ustawia lub korzysta z atrybutu obiektu
        self.posts = []  # ustawia lub korzysta z atrybutu obiektu

    def add_post(self, content):  # definiuje metode nalezaca do klasy
        self.posts.append(content)  # ustawia lub korzysta z atrybutu obiektu
        print(f"{self.username} added a new post: {content}")  # wyswietla tekst lub wartosci w konsoli

    def display_timeline(self):  # definiuje metode nalezaca do klasy
        count = 0  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        print(self.username)  # wyswietla tekst lub wartosci w konsoli
        for i in self.posts:  # rozpoczyna petle przechodzaca po elementach
            count += 1  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
            print(f"{count},{i}")  # wyswietla tekst lub wartosci w konsoli
if __name__ == "__main__":  # sprawdza, czy plik jest uruchamiany bezposrednio
    profile = SocialMediaProfile('johndoe')  # wywoluje metode lub korzysta z obiektu
    profile.add_post("Hello, world!")  # wywoluje metode lub korzysta z obiektu
    profile.add_post("Had a great day at the park!")  # wywoluje metode lub korzysta z obiektu
    profile.add_post("What's up, Natalie? How are you?")  # wywoluje metode lub korzysta z obiektu
    profile.display_timeline()  # wywoluje metode lub korzysta z obiektu
