
month = int(input("Month: "))
day = int(input("Day: "))

sum_days = 0

if month<=6:
    sum_days =(month - 1 ) * 31 + day
elif month<=12:
    sum_days = 186 + (month - 7) * 30 + day
else:
    print("Error:out of range")
if month<=12 :
    print("Days from start of year :")
    print(sum_days)

    input()

