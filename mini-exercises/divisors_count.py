

n = 1

while n <= 1000:
    count = 0
    i = 1

    while i <= n:
        if n % i == 0 :
            count += 1
        i += 1
    print (n ," = ", count)         
    n += 1

input()