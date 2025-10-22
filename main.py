from bazaKsiazek import BazaKsiazek
from interfejs import InterfejsGraficzny
import tkinter as tk

def main():
    root = tk.Tk()
    baza = BazaKsiazek()
    baza.odczyt_z_pliku("baza_ksiazek.txt")
    InterfejsGraficzny(root, baza)
    root.mainloop()

if __name__ == "__main__":
    main()
