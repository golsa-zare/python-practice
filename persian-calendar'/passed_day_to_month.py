
passed_day = int(input("passed day :"))

if passed_day <= 31 :
 print("Month : Farvardin")
 print("Day :", passed_day)

elif passed_day <= 62 :
     print("Month : Ordibehesht")
     print("Day :", passed_day - 31)


elif passed_day <= 93 :
     print("Month : Khordad")
     print ("Day :", passed_day - 62)


elif passed_day <= 124 :
     print ("Month : Tir")
     print ("Day : " , passed_day - 93)

elif passed_day <= 155 :
     print ("Month : Mordad")
     print ("Day : " , passed_day - 124)

elif passed_day <= 186 :
     print ("Month : Sharivar")
     print ("Day : " , passed_day - 155)


elif passed_day <= 216 :
     print ("Month : Mehr")
     print ("Day : " , passed_day - 186)


elif passed_day <= 246 :
     print ("Month : Aban ")
     print ("Day : " , passed_day - 216)

elif passed_day <= 276 :
     print ("Month : Azar")
     print ("Day : " , passed_day - 246)

elif passed_day <= 306 :
     print ("Month : Day")
     print ("Day : " , passed_day - 276)

elif passed_day <= 336 :
     print ("Month : Bahman")
     print ("Day : " , passed_day - 306) 

elif passed_day <= 365 :
     print ("Month : Esfand")
     print ("Day : " , passed_day - 336)



else:
   print("Error : out of range")


input()