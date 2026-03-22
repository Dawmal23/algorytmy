import gen_licz
import time
def sort(tablica):
    czas_start=time.perf_counter()
    for i in range(1, len(tablica)):
        pomoc=tablica[i]
        j=i-1
        while j>=0 and pomoc < tablica[j]:
            tablica[j+1] =tablica[j]
            j-=1
        tablica[j+1]=pomoc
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