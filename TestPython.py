matriks = [
    [0, 0, 0,],
    [0, 0, 0,],
    [0, 0, 0,],
]

for i in range(3):
    for j in range(3):

        if i >= j :
            matriks[i][j] = j + 1

        else:
            matriks[i][j] = 0
for i in range(3):
    print(matriks[i])
