import numpy as np

a =  np.array([[1,2,3],
               [3,4,6]])

b = np.ones([3,1]) # ingat ordo matrix, hanya bisa perkalian A = Ax * Ay, B = Bx * By, Ay = Bx, A * B = Ax * By

print("matrix a:")
print(a)

print("matrix b:")
print(b)

# perkalian matrix
c1 = np.dot(a, b)
c2 = a.dot(b) # tunggu belajar oop biar paham

print("matrix c2:")
print(c2)