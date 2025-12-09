import numpy as np

a = np.floor(np.random.randn(1,6)*10)

print(a)
print("nilai maks dari a:", a.max())
print("posisi maks dari a:", a.argmax()+1) # argmax = argumenT max posisinya dimana
print("nilai min dari a:", a.min())
print("posisi min dari a:", a.argmin()+1) # argmin = argumenT min posisinya dimana

print("mengurutkan nilai a:")
print(np.sort(a))
print(np.argsort(a)) # posisi masing2 elemen saat sebelum diurutkan