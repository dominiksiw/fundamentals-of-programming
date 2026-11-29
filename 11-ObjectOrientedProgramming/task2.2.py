class Song:  # definiuje klase, czyli wzorzec obiektu
   def __init__(self,artist, title, album, year):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
      self.artist = artist  # ustawia lub korzysta z atrybutu obiektu
      self.title = title  # ustawia lub korzysta z atrybutu obiektu
      self.album = album  # ustawia lub korzysta z atrybutu obiektu
      self.year = year  # ustawia lub korzysta z atrybutu obiektu
      
      
      
   def __str__(self):  # definiuje metode nalezaca do klasy
      return f"Performer: {self.artist}\nTitle:     {self.title}\nAlbum:     {self.album}\nYear:      {self.year}"  # zwraca wynik z metody
   
      
      
      

song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)  # wywoluje metode lub korzysta z obiektu
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)  # wywoluje metode lub korzysta z obiektu

print(song1)  # wyswietla tekst lub wartosci w konsoli
print()  # wyswietla tekst lub wartosci w konsoli
print(song2)  # wyswietla tekst lub wartosci w konsoli
