import numpy as np

a = np.floor(np.random.randn(2,2)*10)

print(a)
print("nilai maks dari a:", a.max())
print("posisi maks dari a:", a.argmax()+1) # cara ngitungnya habiskan dulu 1 baris dihitung, habis itu turun
print("nilai min dari a:", a.min())
print("posisi min dari a:", a.argmin()+1)

print("mengurutkan nilai a:")
print(np.sort(a))
print(np.argsort(a)) # posisi masing2 elemen saat sebelum diurutkan per baris