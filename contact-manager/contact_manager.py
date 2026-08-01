from os import system

contact_list = list()

while True:
    action = int(input("1/ Add contact\n2/ Show contact\n3/ Delete contact\n4/ Search contact\n5/ Exit\n\n action : "))
    system('cls')
    
    if action == 1:
        phone_number = input("Enter phone Number :")
        exists_phone = False
        
        for contact in contact_list:
            if contact[2] == phone_number:
                exists_phone = True
                break
        
        if exists_phone:
            system('cls')
            print(phone_number, "exist\n\n")
            continue
        
 
        firstname = input("Enter name:")
        lastname = input("Enter lastname:")
        contact = (firstname, lastname, phone_number) 
        
        contact_list.append(contact)
        system("cls")

    elif action == 2:
        
        for contact in contact_list:
            print(*contact, sep=" , ")

    elif action == 3:
        phone_number = input("Phone Number :")
        found = False

        for contact in contact_list:
            if contact[2] == phone_number:
                contact_list.remove(contact)
                system('cls')
                found = True
                break
        if not found:
            system('cls')
            print(phone_number, "doesn't exist\n\n")

    elif action == 4:
        phone_number = input("Phone Number :")
        system('cls')
        found = False
        for contact in contact_list:
            if contact[2] == phone_number:
                print(*contact, sep=" , ")
                found = True
                break
        if not found:
            print(phone_number, "doesn't exist\n\n")

    elif action == 5:
        break
    
    else:
        print("invalid input!!\n\n")


input()