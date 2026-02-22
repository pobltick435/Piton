import time as t
import random as r

while True:
    power = 0
    final_value = 0
    request = r.randint(1,255)

    print("8bit request", request)
    start = t.time()

    p = (input())
    final_value = int(p, 2)
    print(final_value)
    if final_value == request:
        stop = t.time()
        print("You win")
    else:
        stop = t.time()
        print(bin(request))
    print(stop - start)

