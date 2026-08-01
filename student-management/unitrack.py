from os import system
students= []

while True:
    action = int(input("1/ Add student\n2/ Show students\n3/ remove students\n4/ Best student\n5/ Exit\n\naction : "))
    system('cls')

    if action == 1:
            firstname = input("First Name :")
            lastname = input("Last Name :")
            nationalcode = input("National Code :")
            stdid = input("StudentID :")
            gender = input("Gender :")
            age = input("Age :")
            csharp = float(input("Csharp Grade :"))
            java = float(input("Java Grade :"))
            python = float(input("Python Grade :"))
            student = {
      
                          'First Name':firstname ,
                          'Last Name':lastname  ,
                          'National Code': nationalcode, 
                          'StudentID':stdid,
                          'Gender':gender ,
                          'Age':age ,
                          'Csharp Grade':csharp,
                          'Java Grade':java,
                          'Python':python,

                         }        
            students.append(student)

    if action==2:
          for student in students:
            print("First Name: ",student['First Name']  )
            print("Last Name: ",student['Last Name']   )   
            print("National Code :" , student['National Code']  )
            print("StudentID:", student['StudentID']  )
            print("Gender:" , student['Gender']  )
            print("Csharp Grade: " , student['Csharp Grade']  )
            print("Java Grade:" , student['Java Grade']  )
            print("Python Grade:" , student['Python']  )
            print("-"*20)



    if action == 3:
        choice = input("1/ National Code : \n 2/ StudentID : \n\n")

        found = False

        if choice == "1":
            choice_1 = input("Enter a National Code :")
            for student in students:
                if student["National Code"] == choice_1:
                    students.remove(student)
                    found = True
                    print ("Removed successfully")
                    system('cls')
                    break
        elif choice =="2":
            choice_2= input("Enter StudentID :")
                
            for student in students:
                if student["StudentID"] == choice_2:
                    students.remove(student)
                system('cls')
                found = True
                print ("Removed successfully")
                break
        if not found:
            system('cls')
            print( "Student doesn't exist\n\n")

    if action == 4:
        best_student = None
        best_average = 0
        for student in students :
            average =(student["Csharp Grade"] + student["Java Grade"] + student["Python"]) /3
            if average > best_average :
                best_average = average
                best_student = student
        print("Best Student :" , best_student)
        print("Average :" , best_average)

    if action == 5:
        break
    
    else:
       print("invalid input!!\n\n")

input()





        
