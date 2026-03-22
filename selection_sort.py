import gen_licz
import time

def sort(tablica):
    czas_start=time.perf_counter()
    n=len(tablica)
    for i in range(n):
        min=i
        for j in range(i+1,n):
            if tablica[j]<tablica[min]:
                min=j
        tablica[i],tablica[min]=tablica[min],tablica[i]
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
    a=gen_licz.gen(int(n), int(jak))
    print(a)
    print("posortowane")
    print(sort(a))