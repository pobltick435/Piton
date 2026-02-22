import time as t
import colorama as c



a = {
    "I`m wanna da-" : 0.1,
    "I`m wanna dance" : 0.07,
    "In the lights" : 0.11
}

for i in a.keys():
    print("")
    for j in i:
        print(c.Fore.CYAN + j, end = "", flush = True)
        t.sleep(a[i])
    t.sleep(0.4)


