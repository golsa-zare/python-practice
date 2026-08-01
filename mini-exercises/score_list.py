data = [None]*20


for i in range (len(data)):
   data [i]= float(input("enter a score:"))
print ("your scores list : ")

for i in range (len(data)):
    print (data[i], end =" , ")
    
largest = data[0]

for i in range (len(data)):
    if data[i] > largest :
         largest = data[i] 
print("")
print("the maximum number is :", largest)

input()