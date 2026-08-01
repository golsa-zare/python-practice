
from os import system

password = "123"
username = "universe"

flag = False   

for i in range(3):
    if input("Enter your password: ") == password:
        system("cls")       
        flag = True          
        break
    else:
        print("Invalid password!")

if flag:  
    while True:
        if input("Enter your username: ") == username:
            system("cls")
            print("Hi Universe")
            break
        else:
            print("Invalid username!")
else:
    print("You entered wrong password 3 times!")

input()