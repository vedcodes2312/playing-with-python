# prime numbers in some range     

start = int(input("enter start of range"))

end = int(input("enter end of range"))

for n in range(start, end+1):
    if n>1:
        for i in range (2, int(n**0.5)+1):
            if n % i == 0:
                break
        else:
                print(n,end=" ")

# end of code                                        