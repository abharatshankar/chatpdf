import logging

logging.basicConfig(filename="app.log",level=logging.DEBUG,force=True)
logging.debug("this is a debug message")


#there are different types of debug levels are there - DIWEC - debug < Info < Warning < Error < Critical

inputNum = -5

def practice_function(num :int):
    if(num < 0):
        logging.debug(f"{num} is negitive")
    elif(num == 0):
        logging.debug(f"{num} is Zero")
    elif((num > 0) & (num % 2 == 0)):
        logging.debug(f"{num} is Even positive")
    else:
        logging.debug(f"{num} is ")

    
practice_function(num=inputNum)

#--------------------------------------------------
#file handling practice 
#--------------------------------------------------


try:
    with open("biodata.txt","r") as file:
        contetnt = file.read()
        print(contetnt)
except FileNotFoundError:
    logging.debug(f"biodata.txt file not found")


