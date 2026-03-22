import insert_sort
import shell_sort
import selection_sort
import heap_sort
import quick_sort
import gen_licz
import matplotlib.pyplot as plt

"""
#przy pierwszym odpaleniu uruchomić to
import subprocess
import sys
subprocess.check_call([sys.executable, "-m", "pip", "install", 'matplotlib'])
"""
czas_insert=[]
czas_shell=[]
czas_selectio=[]
czas_heap=[]
czas_quick_lewy=[]
czas_quick_losowy=[]
n=[100,500,1000,2000,5000,10000,20000,30000,50000,70000]
ciagi=["Losowy","Rosnący","Malejący","Stały","A-kształtny"]
algorytmy=["Insertion Sort","Shell Sort","Selection Sort","Heap Sort","Quick Sort ze skrajnie lewym kluczem","Quick Sort z losowym kluczem"]
for j in range(0,5):
    czas_insert,czas_selectio,czas_shell,czas_heap,czas_quick_losowy,czas_quick_lewy=[],[],[],[],[],[]
    for i in n:
        a=gen_licz.gen(int(i), int(j))
        _, czas=insert_sort.sort(a.copy())
        czas_insert.append(czas)
        _, czas=shell_sort.sort(a.copy())
        czas_shell.append(czas)
        _, czas=selection_sort.sort(a.copy())
        czas_selectio.append(czas)
        _, czas=heap_sort.sort(a.copy())
        czas_heap.append(czas)
        _, czas=quick_sort.sort(a.copy(),1)
        czas_quick_lewy.append(czas)
        _, czas=quick_sort.sort(a.copy(),2)
        czas_quick_losowy.append(czas)
    plt.figure(figsize=(10,6))
    plt.clf()
    plt.title(ciagi[j])
    plt.plot(n,czas_insert,"b",label="insertion sort")
    plt.plot(n,czas_shell,"g",label="shell sort")
    plt.plot(n,czas_selectio,"r",label="selection sort")
    plt.plot(n,czas_heap,"c",label="heap sort")
    plt.plot(n,czas_quick_lewy,"y",label="quick sort z lewym kluczem")
    plt.plot(n,czas_quick_losowy,"k",label="quick sort z losowym")
    plt.xlabel('długość ciągu')
    plt.ylabel('czas')
    plt.legend()
    plt.grid(True)
    plt.savefig(ciagi[j]+".png", dpi=300)
    plt.show()
    plt.close()