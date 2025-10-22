class Ksiazka:
    def __init__(self, tytul, autor, wydawnictwo, isbn):
        self.tytul = tytul
        self.autor = autor
        self.wydawnictwo = wydawnictwo
        self.isbn = isbn

    def stworz_rekord(self):
        return f"{self.tytul}\t{self.autor}\t{self.wydawnictwo}\t{self.isbn}"
