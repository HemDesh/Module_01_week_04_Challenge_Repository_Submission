import re

def common_words():
    comm_list = ["the", "of", "and"]
    return comm_list

def readfile(read_action):

    with open("test_count_words.txt","r") as file:
        test = file.read().strip().rstrip('\n').lower()
        testlist = test.split()
        for ind, item in enumerate(testlist):
            j = re.sub(r'[^a-zA-Z0-9]', '', item)
            testlist[ind] = j

    newlist = sorted(testlist) 

    if read_action == 2:
        comm_list = common_words()
    else:
        comm_list = []

    return count_words(newlist, comm_list)

def count_words(newlist, comm_list):

    mydict = {}
    myword = ""
    count = 1
    for i in newlist:
        try:
            check_cw = comm_list.index(i)
        except:
            if i == myword:
                count += 1
            else:
                if myword !="":
                    mydict[myword]=count
                count = 1
                myword = i
    mydict[myword]=count

    return mydict

print ("")
while True:
    try:
        read_action = int(input("Type 1 to read file and count words, 2 to read, count and ignore common words : "))
        break
    except:
        continue
print ("")
print (f"Here is what we found in test_count_words.txt {readfile(read_action)}")
print ("")
