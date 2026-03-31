import os
from datetime import datetime

def create_file():
    if not os.path.exists("log.txt"):
        f = open("log.txt","x")
        f.close()

def write_log(mylog):
    create_file
    mylog = "[" + str(datetime.now()) + "] " + mylog
    with open("log.txt","a") as file:
        file.write(mylog + "\n")

mylog = input("Type your log : ")
write_log (mylog) 
print (f"Your log is added to file log.txt")