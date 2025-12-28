import time
import matplotlib.pyplot as plt

# FPB REKURSIF
def fpb_rekursif(a, b):
    if b == 0:
        return a
    return fpb_rekursif(b, a % b)

# FPB ITERATIF
def fpb_iteratif(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# INPUT
iterasi = int(input("Masukkan jumlah pengulangan: "))
jumlah_data = int(input("Masukkan jumlah pasangan data uji: "))
input_a = []
rekursif_time = []
iteratif_time = []

# PROSES PENGUJIAN
for i in range(jumlah_data):
    print(f"\nData ke-{i+1}")
    a = int(input("Masukkan bilangan a: "))
    b = int(input("Masukkan bilangan b: "))
    input_a.append(a)

    # Rekursif
    start = time.perf_counter()
    for _ in range(iterasi):
        kpk = (a * b) // fpb_rekursif(a, b)
    end = time.perf_counter()
    avg_rec = (end - start) / iterasi
    rekursif_time.append(avg_rec)

    # Iteratif
    start = time.perf_counter()
    for _ in range(iterasi):
        kpk = (a * b) // fpb_iteratif(a, b)
    end = time.perf_counter()
    avg_it = (end - start) / iterasi
    iteratif_time.append(avg_it)

    print(f"Hasil untuk a={a}, b={b}")
    print(f"Rekursif rata-rata : {avg_rec * 1e6:.6f} microsecond")
    print(f"Iteratif rata-rata : {avg_it * 1e6:.6f} microsecond")

# grafik
rekursif_us = [t * 1e6 for t in rekursif_time]
iteratif_us = [t * 1e6 for t in iteratif_time]
plt.plot(input_a, rekursif_us, marker='o', label='Rekursif')
plt.plot(input_a, iteratif_us, marker='o', label='Iteratif')

for i in range(len(input_a)):
    plt.text(input_a[i], rekursif_us[i],
             f"{rekursif_us[i]:.3f}",
             fontsize=9, ha='center', va='bottom')

    plt.text(input_a[i], iteratif_us[i],
             f"{iteratif_us[i]:.3f}",
             fontsize=9, ha='center', va='top')

plt.xlabel("Ukuran Input (a)")
plt.ylabel("Waktu Eksekusi (microsecond)")
plt.title("Perbandingan Running Time Algoritma Rekursif dan Iteratif")
plt.legend()
plt.grid(True)

plt.show()