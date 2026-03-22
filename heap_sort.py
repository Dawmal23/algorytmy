import gen_licz
import time

def sort(tablica):
    czas_start=time.perf_counter()
    n=len(tablica)
    for poczatek in range((n-2)//2,-1,-1):
        rodzic=poczatek
        while rodzic*2+1<n:
            dziecko=rodzic*2+1
            if dziecko+1< n and tablica[dziecko]<tablica[dziecko +1]:
                dziecko+=1
            if tablica[rodzic]<tablica[dziecko]:
                tablica[rodzic], tablica[dziecko]=tablica[dziecko], tablica[rodzic]
                rodzic= dziecko
            else:
                break
    for koniec in range(n-1,0,-1):
        tablica[koniec], tablica[0] = tablica[0], tablica[koniec]
        rodzic=0
        while rodzic*2+1<koniec:
            dziecko=rodzic*2+1
            if dziecko+1<koniec and tablica[dziecko]<tablica[dziecko+1]:
                dziecko+=1
            if tablica[rodzic]<tablica[dziecko]:
                tablica[rodzic],tablica[dziecko]=tablica[dziecko],tablica[rodzic]
                rodzic=dziecko
            else:
                break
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