import numpy as np

# membuat vector
a = np.array([1,2,3,4,5])
b = np.array([1.5, 2.5, 3, 4])

# membuat vector dengan range
c = np.arange(1,10,2) # (batas bawah, batas atas, step)

# membuat linspace
d = np.linspace(1,10,4) # intinya rentang 1 sampai 10 dibagi 4

# array multidimensi / matrix
e = np.array([(1,2,3), 
              (4,5,6)])

# matrix dengan nilai nol
f = np.zeros((5,5)) # (banyak baris, banyak kolom)

# matrix dengan nilai nol
g = np.ones((5)) # kalau 1 parameter doang, default baris = 0

# matrix identitas
h1 = np.identity(5) # cuma 1 parameter, karena bentuknya sudah pasti kotak
h2 =  np.eye(5)

# display
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(g)
print(h1)
print(h2)