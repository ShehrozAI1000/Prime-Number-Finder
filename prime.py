# Project: Advanced Prime Number & Factor Finder



# in this way we will get range from the user 
start=int(input("Enter your 1st digit : "))
end=int(input("Enter your 2nd digit : "))

print("\n","*****","Range is from", str(start), "to" , str(end),"*****")

# here use of for loop to check every number between range 

for num in range(start, end+1):
    if num<2:
        continue
    is_prime=True

# use it for checking that is there any factor or not ??
 
    for i in range(2,num):
        if num%i==0:
            is_prime=False
            break
# last step for showing the result 

    if is_prime:
        print(num, "This is Prime number ")
    else:
        print(num, "This is not a prime number beacause it divides by",i)

# Here program complete and close and you can not move forward 

print("****  Thanks Close Program  *****")