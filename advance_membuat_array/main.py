import numpy as np

# membuat matrix dengan tipe data tertentu

a = np.array(([1,2,3],
              [4,5,6]),
              dtype = float)

# membuat array menggunakan fuction

def kuadrat(baris, kolom):
    return kolom ** 2

def jumlah(baris, kolom):
    return (baris + kolom)

b = np.fromfunction(kuadrat, (1,10), dtype = int) # (fungsi, ukuran matriks, tipe)
c = np.fromfunction(jumlah, (4,4), dtype = float)

# membuat array atau matrix dengan menggunakan iterable

iterable = (x*x for x in range(5))
d = np.fromiter(iterable, dtype = int)

# multitype array

dtipe = [("nama", "S255"), ("tinggi", int)]

data = [
    ("ucup", 150),
    ("otong", 160),
    ("mario", 180)
]

e = np.array(data, dtype = dtipe)

print(b)
print(c)
print(d)
print(e)
print(e[0])