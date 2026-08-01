from os import system 

sum = 0
flag = True

while flag:
    number = float(input("Please enter a number :"))
    sum += number

    user_choice = " "
    while user_choice != "yes" and user_choice != "no":
        user_choice = input("Would you like to continue ? (yes/no)")


    system("cls")

    if user_choice == "no":
        flag = False 
   

print("Sum of numbers is :" , sum ) 

input()