import string

def check_length(mypass, from_len, to_len, len_criteria):
    if len(mypass) <from_len or len(mypass) > to_len:
        return (len_criteria)
    else:
        return ("")    


def check_small(mypass, small_alpha):
    islow = any(c.islower() for c in mypass)
    if islow:
        return ("")
    else:
        return (small_alpha)

def check_big(mypass, big_alpha):
    if any(c.isupper() for c in mypass):
        return ("")
    else:
        return (big_alpha)

def check_num(mypass, num_criteria):
    if any(c.isdigit() for c in mypass):
        return ("")
    else:
        return (num_criteria)

def check_spl(mypass, spl_criteria):
    spl_chars = set(string.punctuation)

    if any(c in spl_chars for c in mypass):
        return ("")
    else:
        return (spl_criteria)


def check_space(mypass, no_space):
    if any(c in " " for c in mypass):
        return (no_space)
    else:
        return ("")


def get_results(result, counter,pass_strong):

    if len_check or small_alpha_check or big_alpha_check  or num_check or spl_check or spc_check :
        result +=" should \n" 
        if len_check:
            result += "--" + len_criteria
            counter += 1
            if small_alpha_check  or big_alpha_check  or num_check or spl_check or spc_check :
                result += " & \n"

        if small_alpha_check :
            result += "--" + small_alpha_check
            counter += 1
            if big_alpha_check  or num_check or spl_check or spc_check :
                result += " &  \n"

        if big_alpha_check :
            result += "--" + big_alpha_check
            counter += 1
            if num_check or spl_check or spc_check :
                result += " &  \n"
        
        if num_check:
            result += "--" + num_criteria
            counter += 1
            if spl_check or spc_check :
                result += " &  \n"
        
        if spl_check:
            result += "--" + spl_criteria
            counter += 1
            if spc_check :
                result += " &  \n"

        if spc_check:
            result += "--" + no_space 
            counter += 1
        
        result += " \n\n"

        if counter >4:
            result += "Password is very weak"
        elif counter >=2:
            result += "Password strength is weak"
        else:
            result += "Password strength is medium"

        result += "\n"
        result += "Try again"
        result += "\n"

    else:
        result += "is STRONG!!!"
        result += " \n"
        pass_strong = True

    return result, counter,pass_strong


def show_menu(len_criteria, small_alpha, big_alpha, num_criteria, spl_criteria, no_space):
    print ("")
    print ("Password should ")
    print ("1. "+len_criteria)
    print ("2. "+small_alpha)
    print ("3. "+big_alpha)
    print ("4. "+num_criteria)
    print ("5. "+spl_criteria)
    print ("6. "+no_space)
    print ("")

def define_criteria(from_len, to_len):
    len_criteria = "be between "+ str(from_len) +" to " + str(to_len) + " characters long"
    small_alpha = "contain at aleast one small English alphabet"
    big_alpha = "contain at aleast one big English alphabet"
    num_criteria = "have at least one number"
    spl_criteria = "have at least one special character"
    no_space = "not have any spaces"
    return(len_criteria, small_alpha, big_alpha, num_criteria, spl_criteria, no_space)

from_len=8
to_len = 12
len_criteria, small_alpha, big_alpha, num_criteria, spl_criteria, no_space = define_criteria(from_len, to_len)
show_menu(len_criteria, small_alpha, big_alpha, num_criteria, spl_criteria, no_space)
pass_strong = False

while not pass_strong:

    mypass = input("Type something to check the password strength : ")
    print ("")

    len_check = check_length(mypass, from_len, to_len, len_criteria)

    small_alpha_check = check_small(mypass,small_alpha)

    big_alpha_check = check_big(mypass,big_alpha)

    num_check = check_num(mypass,num_criteria)

    spl_check = check_spl(mypass, spl_criteria)

    spc_check = check_space(mypass, no_space)

    result ="Passord "
    counter = 0

    result, counter, pass_strong = get_results(result, counter, pass_strong)

    print (result)
    print ("")
