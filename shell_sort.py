import gen_licz
import time
def odstepy(n):
    odstep=[]
    k=0
    while True:
        ods1=9*(4**k-2**k)+1
        ods2=4**(k+2)-3*2**(k+2)+1
        if ods1<n:
            odstep.append(ods1)
        if ods2<n:
            odstep.append(ods2)
        else:
            break
        k+=1
    return sorted(list(set(odstep)), reverse=True)
        
def sort(tablica):
    czas_start=time.perf_counter()
    n=len(tablica)
    odstep=odstepy(n)
    for i in odstep:
        for j in range(i, n):
            pomoc=tablica[j]
            k=j
            while k >= i and tablica[k-i] > pomoc:
                tablica[k]=tablica[k-i]
                k-=i
            tablica[k]=pomoc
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