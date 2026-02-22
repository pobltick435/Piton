import math as m

base :int = 0
power :int = 0

baset :int = 3
powert :int = 3

def powered(a, b):
    poret = []
    while len(poret) < b:
        poret.append(a)
    result = m.prod(poret)
    print(result)

powered(baset, powert)
powered(base, power)
