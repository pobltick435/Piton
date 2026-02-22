import random as r
import string as str

def generate_password():
    password : str = "".join(r.choices(str.printable, k=8))
    print(password)
    return(password)

def save_password(passname,password):
    with open("password.txt", "a") as file:
        file.write("\n" + "\n" + passname + "\n")
        file.write(password)

while True:
    choise = int(input("1.set password\n2.generate password\n3.set password name\n4.save password\n5.exit\n "))
    if choise == 1:
        password : str = input("Enter your password: ")
    if choise == 2:
        password = generate_password()
    if choise == 3:
        passname = input("Enter password name : ")
    if choise == 4:
        save_password(passname,password)
    if choise == 5:
        break