# tv.py file
class TV:  # definiuje klase, czyli wzorzec obiektu
    def __init__(self):  # definiuje konstruktor uruchamiany przy tworzeniu obiektu
        self.is_on = False  # ustawia lub korzysta z atrybutu obiektu
        self.channel_no = 1  # ustawia lub korzysta z atrybutu obiektu
        self.channels = []  # ustawia lub korzysta z atrybutu obiektu
        self.volume = 0  # ustawia lub korzysta z atrybutu obiektu

    def turn_off(self):  # definiuje metode nalezaca do klasy
        self.is_on = False  # ustawia lub korzysta z atrybutu obiektu

    def turn_on(self):  # definiuje metode nalezaca do klasy
        self.is_on = True  # ustawia lub korzysta z atrybutu obiektu

    def set_channel(self,new_channel_no):  # definiuje metode nalezaca do klasy
        self.channel_no = new_channel_no  # ustawia lub korzysta z atrybutu obiektu

    def set_channels(self, channels_list):  # definiuje metode nalezaca do klasy
        self.channels = channels_list  # ustawia lub korzysta z atrybutu obiektu

    def volume_up(self):  # definiuje metode nalezaca do klasy
        if self.volume < 10:  # sprawdza warunek
            self.volume += 1  # ustawia lub korzysta z atrybutu obiektu

    def volume_down(self):  # definiuje metode nalezaca do klasy
        if self.volume > 0:  # sprawdza warunek
            self.volume -= 1  # ustawia lub korzysta z atrybutu obiektu

    def show_channels(self):  # definiuje metode nalezaca do klasy
        print('Channel list:')  # wyswietla tekst lub wartosci w konsoli
        count = 0  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
        for channel in self.channels:  # rozpoczyna petle przechodzaca po elementach
            count += 1  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
            print(f"{count}. {channel}")  # wyswietla tekst lub wartosci w konsoli

    def show_status(self):  # definiuje metode nalezaca do klasy
        if self.is_on:  # sprawdza warunek
            if self.channel_no <= len(self.channels):  # sprawdza warunek
                name = self.channels[self.channel_no - 1]  # ustawia zmienna pomocnicza lub aktualizuje jej wartosc
                print(f"TV is on, channel {self.channel_no} ({name}), volume {self.volume}")  # wyswietla tekst lub wartosci w konsoli
            else:  # wykonuje blok, gdy warunki nie zostaly spelnione
                print(f"TV is on, channel {self.channel_no}, volume {self.volume}")  # wyswietla tekst lub wartosci w konsoli
        else:  # wykonuje blok, gdy warunki nie zostaly spelnione
            print("TV is off")  # wyswietla tekst lub wartosci w konsoli

# tv_show.py file

def main():  # definiuje metode nalezaca do klasy
    my_tv = TV()  # przypisuje wartosc do zmiennej
    my_tv.show_status()  # wykonuje instrukcje kodu
    my_tv.turn_on()  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu
    my_tv.show_channels()  # wykonuje instrukcje kodu
    my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])  # wykonuje instrukcje kodu
    my_tv.show_channels()  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu

    my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "TVP Info"])  # wykonuje instrukcje kodu
    my_tv.set_channel(4)  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu
    my_tv.set_channel(7)  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu
    my_tv.set_channel(10)        # poza zakresem - brak nazwy  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu

    for i in range(12):           # 12x volume_up, zeby sprawdzic limit 10  # rozpoczyna petle przechodzaca po elementach
        my_tv.volume_up()  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu
    my_tv.volume_down()  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu

    my_tv.turn_off()  # wykonuje instrukcje kodu
    my_tv.show_status()  # wykonuje instrukcje kodu

if __name__ == "__main__":  # sprawdza, czy plik jest uruchamiany bezposrednio
   main()  # uruchamia glowna funkcje programu
