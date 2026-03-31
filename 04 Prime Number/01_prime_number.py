import math

def is_prime(mynum):
    if mynum < 2 :
        return ("False")
    elif mynum == 2:
        return ("True")
    else:
        sqrt_int = int(math.sqrt(mynum))
        prime_number = True
        for i in range(sqrt_int+1):
            if i > 1 :
                float_div = mynum / i
                int_div = int(mynum/i)
                if float_div == int_div:
                    prime_number=False 
                    break

    return prime_number

print ("")
mynum = int(input("Type number to find out if it is a prime number : "))
print ("")
print (f"Your number is a prime number : {is_prime(mynum)}")