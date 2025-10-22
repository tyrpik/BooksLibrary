from ksiazka import Ksiazka
import tkinter as tk


class InterfejsGraficzny:

        def __init__(self, root, baza):
            self.root = root
            self.baza = baza
            self.nazwa_pliku = "baza_ksiazek.txt"

            root.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}")
            root.title("Baza Książek")
            root.configure(bg="#FFFFF0")

            tk.Label(
                root,
                text="Baza Książek",
                font=("Arial", 30),
                bg="#FFFFF0",
                fg="#341d08"
            ).pack(pady=20)

            # TKntener Frame dla przycisków
            frame = tk.Frame(root, bg="#FFFFF0")
            frame.pack(pady=10)

            button_dodaj = tk.Button(
                frame,
                compound=tk.CENTER,
                text="Dodaj książkę",
                width=20,
                height=3,
                command=self.dodaj_ksiazke,
                font=("Arial", 20),
                bg="#341d08",
                fg="#FFFFF0"
            )
            button_dodaj.grid(row=0, column=0, padx=10)

            button_usun = tk.Button(
                frame,
                compound=tk.CENTER,
                text="Usuń książkę",
                width=20,
                height=3,
                command=self.usun_ksiazke,
                font=("Arial", 20),
                bg="#341d08",
                fg="#FFFFF0"
            )
            button_usun.grid(row=0, column=1, padx=10)

            button_wypisz = tk.Button(
                frame,
                compound=tk.CENTER,
                text="Wypisz katalog",
                width=20,
                height=3,
                command=self.wypisz,
                font=("Arial", 20),
                bg="#341d08",
                fg="#FFFFF0"
            )
            button_wypisz.grid(row=0, column=2, padx=10)

            button_wyszukaj = tk.Button(
                frame,
                compound=tk.CENTER,
                text="Wyszukaj pozycję",
                width=20,
                height=3,
                command=self.wyszukaj_pozycje,
                font=("Arial", 20),
                bg="#341d08",
                fg="#FFFFF0"
            )
            button_wyszukaj.grid(row=0, column=3, padx=10)


        def dodaj_ksiazke(self):
            def zapisz():
                tytul = entry_tytul.get()
                autor = entry_autor.get()
                wydawnictwo = entry_wydawnictwo.get()
                isbn = entry_isbn.get()

                if not tytul or not autor or not wydawnictwo or not isbn:
                    result_label.config(text="Uzupełnij wszystkie pola.")
                    return

                if self.baza.czy_istnieje_isbn(isbn):
                    result_label.config(text="Podany numer ISBN już istnieje, wprowadź inny numer.")

                else:
                    self.baza.dodaj(Ksiazka(tytul, autor, wydawnictwo, isbn))
                    self.baza.zapis_do_pliku(self.nazwa_pliku)
                    result_label.config(text="Książka została poprawnie dodana do bazy.")
                    result_label.after(500, lambda: top.destroy())

            top = tk.Toplevel(self.root, bg="#FFFFF0")
            top.title("Dodaj książkę")
            top.geometry("680x450+460+300")

            tk.Label(top, text="Tytuł:", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)
            entry_tytul = tk.Entry(top)
            entry_tytul.pack()

            tk.Label(top, text="Autor:", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)
            entry_autor = tk.Entry(top)
            entry_autor.pack()

            tk.Label(top, text="Wydawnictwo:", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)
            entry_wydawnictwo = tk.Entry(top)
            entry_wydawnictwo.pack()

            tk.Label(top, text="ISBN:", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)
            entry_isbn = tk.Entry(top)
            entry_isbn.pack()

            result_label = tk.Label(top, text="", font=("Arial", 10), bg="#FFFFF0")
            result_label.pack(pady=5)

            tk.Button(top, text="Zapisz", command=zapisz, font=("Arial", 10), bg="#0f6a08", fg="#FFFFF0").pack(pady=10)


        def usun_ksiazke(self):
            def zapisz():
                isbn = entry_isbn.get()
                if not isbn:
                    result_label.config(text="Pole ISBN nie może być puste!")
                    return

                if self.baza.czy_istnieje_isbn(isbn):
                    self.baza.usun(isbn)
                    self.baza.zapis_do_pliku(self.nazwa_pliku)
                    result_label.config(text="Książka została poprawnie usunięta z bazy.")
                    result_label.after(500, lambda: top.destroy())

                else:
                    result_label.config(text="Podany numer ISBN nie istnieje w bazie, podaj inny numer.")

            top = tk.Toplevel(self.root, bg="#FFFFF0")
            top.title("Usuń książkę")
            top.geometry("680x450+460+300")

            tk.Label(top, text="ISBN:", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)
            entry_isbn = tk.Entry(top)
            entry_isbn.pack()

            result_label = tk.Label(top, text="", font=("Arial", 10), bg="#FFFFF0")
            result_label.pack(pady=5)

            usun_button = tk.Button(top, text="Usuń", command=zapisz, font=("Arial", 10), bg="#0f6a08", fg="#FFFFF0")
            usun_button.pack(pady=10)

            if not self.baza.lista_ksiazek:
                usun_button.config(state=tk.DISABLED)
                result_label.config(text="Baza książek jest pusa.")
                return

        def wypisz(self):
            top = tk.Toplevel(self.root, bg="#FFFFF0")
            top.title("Zawartość bazy:")
            top.geometry("680x450+460+300")

            tk.Label(
                top,
                text="Zawartość bazy:",
                font=("Arial", 20),
                bg="#FFFFF0",
                fg="#341d08"
            ).pack(pady=20)

            frame1 = tk.Frame(top)
            frame1.pack(expand=True, fill="both")

            text = tk.Text(frame1, wrap="word", font=("Arial", 10), bg="#FFFFF0")
            text.pack(side="left", expand=True, fill="both")

            scrollbar = tk.Scrollbar(frame1, orient="vertical", command=text.yview)
            scrollbar.pack(side="right", fill="y")

            text.config(yscrollcommand=scrollbar.set)

            for ksiazka in self.baza.lista_ksiazek:
                text.insert("end", ksiazka.stworz_rekord() + "\n")

        def wyszukaj_pozycje(self):

            def enable_buttons():
                tytul_button.config(state=tk.NORMAL)
                autor_button.config(state=tk.NORMAL)
                wydawnictwo_button.config(state=tk.NORMAL)
                isbn_button.config(state=tk.NORMAL)

            def wyszukaj():
                wartosc = entry_wartosc.get().strip()

                if not wartosc:
                    result_label.config(text="Podaj wartość do wyszukania.", font=("Arial", 10), bg="#FFFFF0")
                    return

                wyniki = self.baza.wyszukaj(wartosc, kryterium)
                text.delete("1.0", tk.END)

                if not wyniki:
                    text.insert("end", "Nie znaleziono wyników dla podanych kryteriów wyszukiwania.\n")
                else:
                    for wynik in wyniki:
                        text.insert("end", wynik.stworz_rekord() + "\n")

                enable_buttons()


            def ustaw_kryterium_tytul():
                nonlocal kryterium
                kryterium = "tytul"
                disable_buttons()

            def ustaw_kryterium_autor():
                nonlocal kryterium
                kryterium = "autor"
                disable_buttons()

            def ustaw_kryterium_wydawnictwo():
                nonlocal kryterium
                kryterium = "wydawnictwo"
                disable_buttons()

            def ustaw_kryterium_isbn():
                nonlocal kryterium
                kryterium = "isbn"
                disable_buttons()

            def disable_buttons():
                tytul_button.config(state=tk.DISABLED)
                autor_button.config(state=tk.DISABLED)
                wydawnictwo_button.config(state=tk.DISABLED)
                isbn_button.config(state=tk.DISABLED)


            top = tk.Toplevel(self.root, bg="#FFFFF0")
            top.title("Wyszukaj pozycję")
            top.geometry("680x450+460+300")
            kryterium = ""

            tk.Label(top, text="Wybierz kategorię wyszukiwania", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)

            # Kontener Frame dla przycisków
            frame = tk.Frame(top, bg="#FFFFF0")
            frame.pack(pady=10)

            tytul_button = tk.Button(
                frame,
                compound=tk.CENTER,
                text="TYTUŁ",
                command=ustaw_kryterium_tytul,
                font=("Arial", 15),
                bg="#0f6a08",
                fg="#FFFFF0"
            )
            tytul_button.grid(row=0, column=0, padx=10)

            autor_button = tk.Button(
                frame,
                compound=tk.CENTER,
                text="AUTOR",
                command=ustaw_kryterium_autor,
                font=("Arial", 15),
                bg="#0f6a08",
                fg="#FFFFF0"
            )
            autor_button.grid(row=0, column=1, padx=10)

            wydawnictwo_button = tk.Button(
                frame,
                compound=tk.CENTER,
                text="WYDAWNICTWO",
                command=ustaw_kryterium_wydawnictwo,
                font=("Arial", 15),
                bg="#0f6a08",
                fg="#FFFFF0"
            )
            wydawnictwo_button.grid(row=0, column=2, padx=10)

            isbn_button = tk.Button(
                frame,
                compound=tk.CENTER,
                text="ISBN",
                command=ustaw_kryterium_isbn,
                font=("Arial", 15),
                bg="#0f6a08",
                fg="#FFFFF0"
            )
            isbn_button.grid(row=0, column=3, padx=10)

            tk.Label(top, text="Podaj wartosc do wyszukania", font=("Arial", 10), bg="#FFFFF0").pack(pady=5)
            entry_wartosc = tk.Entry(top)
            entry_wartosc.pack()


            tk.Button(top, text="Wyszukaj", command=wyszukaj, font=("Arial", 10), bg="#0f6a08", fg="#FFFFF0").pack(pady=10)

            frame1 = tk.Frame(top)
            frame1.pack(expand=True, fill="both")

            text = tk.Text(frame1, wrap="word", font=("Arial", 10), bg="#FFFFF0")
            text.pack(side="left", expand=True, fill="both")

            scrollbar = tk.Scrollbar(frame1, orient="vertical", command=text.yview)
            scrollbar.pack(side="right", fill="y")

            text.config(yscrollcommand=scrollbar.set)

            result_label = tk.Label(top, text="", fg="Black")
            result_label.pack(pady=5)

