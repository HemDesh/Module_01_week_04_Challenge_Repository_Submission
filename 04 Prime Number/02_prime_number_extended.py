import math

def is_prime(mynum):
    if mynum < 2 :
        pass
    elif mynum == 2:
        prime_list=[2]
    else:
        prime_list=[2]
        for n in range(3,mynum,1):
            sqrt_int = int(math.sqrt(n))
            prime_number = True
            # print (f"SQRT of {n} is {sqrt_int}")
            for i in range(sqrt_int+1):
                if i > 1 :
                    float_div = n / i
                    int_div = int(n/i)
                    # print (i)
                    # print (float_div)
                    # print (int_div)
                    if float_div == int_div:
                        prime_number=False 
                        break
            if prime_number:
                prime_list.append(n)

        prime_string_new = prime_string(prime_list)

    return prime_string_new

def prime_string(prime_list):
    prime_string_new = ""
    # print (prime_list)
    counter=0
    for i in prime_list:
        prime_string_new += str(i)
        if counter < len(prime_list)-1:
            prime_string_new += ","
        counter+=1
    return prime_string_new


print ("")
mynum = int(input("Type number to find out if it is a prime number : "))
print ("")
print (f"All the prime numbers upto this number : {is_prime(mynum)}")