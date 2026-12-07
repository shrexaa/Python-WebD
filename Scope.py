<<<<<<< HEAD
#SCOPE OF VARIABLES (LOCAL AND GLOBAL VARIABLES)
# ------------LOCAL VARIABLES----------------
def add(): # function                        |
    a = 10 # local variable                  |
    b = 20 # local variable                  |
    c = a + b #calculate sum                 |
    print(c) #print                          |
add() # calling the function                 |
#------------GLOBAL VARIABLES----------------
a = 10 # global variable                     |
b = 20 # global variable                     |
def add(): #function                         |
    c = a + b # calculate sum                |
    print(c) # print                         |
add() # calling the function                 |
print(a) # print global variable             |
#_--------------------------------------------
#------------MODIFYING GLOBAL VARIABLES WITH KEYWORD----------------
a = 10 # global variable                                           |
def change(): # function                                           |
    global a # declare global variable                             |
    a = 50 # change the value of global variable                   |
    print(a) # print the value od global variable                  |
change() # calling the function                                    |
print(a) # print the modified global variable                      | 
#-------------------------------------------------------------------
# -------------------- NON LOCAL --------------------
def outer(): # function                             |
    count = 10 # local variable                     |
    def inner(): # inner function                   |
        nonlocal count # declare nonlocal variable  |
        count += 1 # increment the value of count   |
    inner() # call inner function                   |
    print(count) # print the value of count         |
outer() # call outer function                       |
#----------------------------------------------------
=======
#SCOPE OF VARIABLES (LOCAL AND GLOBAL VARIABLES)
# ------------LOCAL VARIABLES----------------
def add(): # function                        |
    a = 10 # local variable                  |
    b = 20 # local variable                  |
    c = a + b #calculate sum                 |
    print(c) #print                          |
add() # calling the function                 |
#------------GLOBAL VARIABLES----------------
a = 10 # global variable                     |
b = 20 # global variable                     |
def add(): #function                         |
    c = a + b # calculate sum                |
    print(c) # print                         |
add() # calling the function                 |
print(a) # print global variable             |
#_--------------------------------------------
#------------MODIFYING GLOBAL VARIABLES WITH KEYWORD----------------
a = 10 # global variable                                           |
def change(): # function                                           |
    global a # declare global variable                             |
    a = 50 # change the value of global variable                   |
    print(a) # print the value od global variable                  |
change() # calling the function                                    |
print(a) # print the modified global variable                      | 
#-------------------------------------------------------------------
>>>>>>> febf9e66becc692f7b5869b12f6c47cfb010037b
