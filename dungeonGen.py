import random as r

dgrid = []

gridW = int(input("grid width:"))
gridH = int(input("grid height:"))

for i in range(0, gridW*gridH):
    dgrid.append(0)

dgrid.append(1)
dgrid.remove(0)

r.shuffle(dgrid)

print(dgrid)