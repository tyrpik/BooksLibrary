import os
from ksiazka import Ksiazka


class BazaKsiazek:
    def __init__(self):
        self.lista_ksiazek = []

    def dodaj(self, ksiazka):
        self.lista_ksiazek.append(ksiazka)

    def usun(self, isbn):
        # list comprehension - tworzenie nowej listy na podstawie istniejącej
        self.lista_ksiazek = [ksiazka for ksiazka in self.lista_ksiazek if ksiazka.isbn != isbn]

    def wyszukaj(self, wartosc, kryterium):
        wyniki = []
        wartosc = wartosc.lower()
        for ksiazka in self.lista_ksiazek:
            if ((kryterium == 'tytul' and wartosc in ksiazka.tytul.lower()) or
                    (kryterium == 'autor' and wartosc in ksiazka.autor.lower()) or
                    (kryterium == 'wydawnictwo' and wartosc in ksiazka.wydawnictwo.lower()) or
                    (kryterium == 'isbn' and ksiazka.isbn == wartosc)):
                wyniki.append(ksiazka)

        return wyniki


    def zapis_do_pliku(self, nazwa_pliku):
        with open(nazwa_pliku, 'w', encoding='utf-8') as plik:
            for ksiazka in self.lista_ksiazek:
                plik.write(ksiazka.stworz_rekord() + "\n")

    def odczyt_z_pliku(self, nazwa_pliku):
        if not os.path.exists(nazwa_pliku):
            return

        self.lista_ksiazek.clear()
        with open(nazwa_pliku, 'r', encoding='utf-8') as plik:
            for linia in plik:
                tytul, autor, wydawnictwo, isbn = linia.strip().split('\t')
                self.dodaj(Ksiazka(tytul, autor, wydawnictwo, isbn))

    def czy_istnieje_isbn(self, szukany_isbn):
        # any() zwraca True jeśli warunek jest spełniony dla którejkolwiek książki w liście
        return any(ksiazka.isbn == szukany_isbn for ksiazka in self.lista_ksiazek)
