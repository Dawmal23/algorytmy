import insert_sort
import shell_sort
import selection_sort
import heap_sort
import quick_sort
import gen_licz
import tkinter as tk
from tkinter import messagebox, ttk

#sortowanie dużych liczb w mainie strasznie wydłuża szybciej sprawdzić bezpośrednio w pliku sortującym

def start():
    n=int(okno_n.get())
    jak_generuje=okno_jak_generuje.current()
    jak_sortuje=okno_jak_sortuje.current()
    a=gen_licz.gen(int(n), int(jak_generuje))
    okno_ciag.delete("1.0", tk.END)
    okno_ciag.insert(tk.END, str(a))
    if jak_sortuje==0:
        wynik, czas=insert_sort.sort(a)
    if jak_sortuje==1:
        wynik, czas=shell_sort.sort(a)
    if jak_sortuje==2:
        wynik, czas=selection_sort.sort(a)
    if jak_sortuje==3:
        wynik, czas=heap_sort.sort(a)
    if jak_sortuje==4:
        klucz=int(okno_klucz.get())
        wynik, czas=quick_sort.sort(a,klucz)

    okno_posortowane.delete("1.0",tk.END)
    okno_posortowane.insert(tk.END,str(wynik))
    messagebox.showinfo("Czas sortowania", "Ten ciąg sortował się: "+str(czas)+" sekund") 
root =tk.Tk()
root.title("Algorytmy sortowania")
root.geometry("1920x1080")
tk.Label(root, text="Podaj ile liczb ma znajdować się w zbiorze:").pack(pady=5)

okno_n = tk.Entry(root)
okno_n.pack()

tk.Label(root, text="Jak ma być ułożony ciąg:").pack(pady=5)
okno_jak_generuje=ttk.Combobox(root, values=["Losowy", "Rosnący", "Malejący", "Stały", "A-krztałtny"], state="readonly")
okno_jak_generuje.current(0)
okno_jak_generuje.pack()

tk.Label(root, text="Jaki algorytm sortowania ma być wykorzystany:").pack(pady=5)
okno_jak_sortuje=ttk.Combobox(root, values=["Insertion Sort", "Shell Sort", "Selection Sort", "Heap Sort", "Quick Sort"], state="readonly")
okno_jak_sortuje.current(0)
okno_jak_sortuje.pack()

tk.Label(root, text="Klucz dla quick sort:").pack(pady=2)
okno_klucz=tk.IntVar(value=1)
tk.Radiobutton(root, text="Skrajnie lewy", variable=okno_klucz, value=1).pack()
tk.Radiobutton(root, text="Losowy", variable=okno_klucz, value=2).pack()

okno_przycisk=tk.Button(root, text="Generuj ciąg i sortuj", command=start)
okno_przycisk.pack(pady=10)

tk.Label(root, text="Wygenerowany ciąg:")
okno_ciag=tk.Text(root, height=20, width=100)
okno_ciag.pack(pady=10)

tk.Label(root, text="Ciąg po posortowaniu:")
okno_posortowane=tk.Text(root, height=20, width=100)
okno_posortowane.pack(pady=10)

root.mainloop()