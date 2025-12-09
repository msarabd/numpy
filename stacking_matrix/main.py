import numpy as np

a = [1,2,3]
b = [4,5,6]

aMat = np.zeros((2,3))
bMat = np.ones((2,3))

# stacking matrix, menumpuk matrix

c = np.hstack((a,b)) # ukuran barisnya harus sama
d = np.vstack((a,b)) # ukuran kolomnya harus sama

cMat = np.hstack((aMat, bMat))
dMat = np.vstack((aMat, bMat))

print(c)
print(d)
print(cMat)
print(dMat)
