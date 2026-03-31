import os
from datetime import datetime

def create_file():
    if not os.path.exists("log.txt"):
        f = open("log.txt","x")
        f.close()

def write_log(mylog, mycat):
    create_file
    dblqte = '"'
    mylog = "[" + str(datetime.now()) + "], " + dblqte + mycat + dblqte + ","+ dblqte + mylog + dblqte
    with open("log.txt","a") as file:
        file.write(mylog + "\n")

def read_log_all():
    try:
        print ("This is your log as of today....")
        with open("log.txt","r") as file:
            print(file.read())
    except:
        print ("File log.txt doesn't exist")

def read_log_cat(mycat):
    try:
        print ("This is your log as of today....")
        with open("log.txt","r") as file:
            for line in file:
                # print (line.strip('\n'))
                mylog_set = line.strip('\n').split(",")
                mylogtxt1 = mylog_set[0]
                try:
                    mylogtxt2 = mylog_set[1]
                except:
                    mylogtxt2 = ""
                mylogtxt2 =  mylogtxt2.replace('"', '')
                mylogtxt2 =  mylogtxt2.strip()
                try:
                    mylogtxt3 = mylog_set[2]
                except:
                    mylogtxt3 = ""
                mylogtxt3 =  mylogtxt3.replace('"', '')
                if mylogtxt2 == mycat:
                    print (mylogtxt1+", Cat : "+mylogtxt2+", Log : "+mylogtxt3)
                # print(file.read())
    except:
        print ("File log.txt doesn't exist")



def delete_log():
    if os.path.exists("log.txt"):
        os.remove("log.txt")
        return "log.txt file is deleted ...."
    else:
        return "File log.txt doesn't exist"


print("")
print("Type 1 - write new log, 2 - read log OR 3 - delelte log file : ")
while True:
    try:
        myinput = int(input())
        if myinput >= 1 and myinput <= 3:
            break
    except:
        continue

print("")
if myinput == 1:
    mylog = input("Type your log : ")
    mycat = input("Type category : ")
    write_log (mylog, mycat) 
    print (f"Your log is added to file log.txt")
    print("")
elif myinput == 2:
    print("Type 1 - report specific category , 2 - read all log  : ")
    while True:
        try:
            catopt = int(input())
            if catopt >= 1 and catopt <= 2:
                break
        except:
            continue
    print("")
    if catopt == 1:
        mycat = input("Type category : ")
        print("")
        read_log_cat(mycat)
    else:
        read_log_all()
else:
    print (delete_log())
