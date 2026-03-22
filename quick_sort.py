import gen_licz
import time
import random
import sys

sys.setrecursionlimit(200000)

def sort(tablica,klucz):
    czas_start=time.perf_counter()
    if klucz==1:
        def lewo(tablica):
            if len(tablica)<=1:
                return tablica
            k=tablica[0]
            lewa=[x for x in tablica[1:] if x<=k]
            prawa=[x for x in tablica[1:] if x>k]
            return lewo(lewa)+[k]+lewo(prawa)
        tablica=lewo(tablica)
    if klucz==2:
        def losowy(tablica):
            if len(tablica)<=1:
                return tablica
            generuj=random.randint(0,len(tablica)-1)
            k=tablica[generuj]
            reszta=tablica[:generuj]+tablica[generuj+1:]
            lewa=[x for x in reszta if x<=k]
            prawa=[x for x in reszta if x>k]
            return losowy(lewa)+[k]+losowy(prawa)
        tablica=losowy(tablica)
    czas_koniec=time.perf_counter()
    czas=czas_koniec-czas_start
    return tablica, czas

if __name__ == "__main__":
    n=input("Podaj ile liczb ma znajdować się w zbiorze: ")
    print("0 losowy")
    print("1 rosnący")
    print("2 malejący")
    print("3 stały")
    print("4 A-kształtny")
    jak=input("Podaj w jaki sposób ma być ułożony ciąg: ")
    print("1 skrajnie lewy")
    print("2 losowy")
    klucz=input("Jaki klicz zastosować: ")
    a=gen_licz.gen(int(n), int(jak))
    print(a)
    print("posortowane")
    print(sort(a,klucz))