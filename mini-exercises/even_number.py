count = 0 

num = int(input("enter a number :"))

while num !=0 :
    if num % 2 ==0 :
        count += 1

    num = int(input("enter a number :"))

print("Number of even numbers :", count)

input()