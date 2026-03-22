import random
def gen(n, jak):
    if jak==0:
        tablica=random.sample(range(1,n+1),n)
    elif jak==1:
        tablica=list(range(n))
    elif jak==2:
        tablica=list(range(n, 0, -1))
    elif jak==3:
        tablica=[random.randint(1, 100)]*n
    elif jak==4:
        polowa=(n+1)//2
        rosnie=list(range(1,polowa+1))
        maleje=rosnie[::-1]
        if n%2 !=0:
            tablica=rosnie+maleje[1:]
        else:
            tablica=rosnie+maleje
    return tablica

if __name__ == "__main__":
    n=input("Ile liczb wygenerować: ")
    print("0 losowy")
    print("1 rosnący")
    print("2 malejący")
    print("3 stały")
    print("4 A-kształtny")
    jak=input("Podaj w jaki sposób ma być ułożony ciąg: ")
    print(gen(int(n),int(jak)))