import numpy as np

a = np.array([[1,2,3],
             [4,5,6]])

print("matrix a dengan ukuran:", a.shape) # lama = 2*3
print(a)

# transpose matrix
print("transpose matrix dari a:")
print(a.transpose())
print(np.transpose(a))
print(a.T)

# flattern array, vector baris (menjadikan multidimensi hanya menjadi 1 baris)
print("flattern matrix a:")
print(a.ravel())
print(np.ravel(a))

# reshape matrix
print("reshape matrix a:")
print(a.reshape(3, 2)) # hanya bisa saat jumlah komponen sama, lama = 2*3 = 3*2 = baru

# resize matrix
print("resize matrix a:")
a.resize(3, 2) # bedanya sama reshape, dia mengubah matrixnya permanen
print(a)
print("matrix a dengan ukuran:", a.shape) # baru = 3*2